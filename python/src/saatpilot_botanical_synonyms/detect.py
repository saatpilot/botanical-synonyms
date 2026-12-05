"""Detect scientific plant names in plain text (port of the extension's detect.js)."""

from __future__ import annotations

import re
from functools import lru_cache
import os
from typing import FrozenSet, Iterable, List, Optional


def _read_lines(filename: str) -> FrozenSet[str]:
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", filename)
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    return frozenset(line.strip() for line in text.splitlines() if line.strip())


@lru_cache(maxsize=1)
def load_genera() -> FrozenSet[str]:
    """Return the bundled set of ~41,500 plant genus names (Catalogue of Life)."""
    return _read_lines("genera.txt")


@lru_cache(maxsize=1)
def _stopwords() -> FrozenSet[str]:
    return _read_lines("stopwords.txt")


@lru_cache(maxsize=1)
def _sentence_words() -> FrozenSet[str]:
    return _read_lines("sentence_words.txt")


_GENUS_RE = re.compile(r"\b[A-Z][a-z]{2,}(?:-[A-Z][a-z]+)?\b")
_HYBRID_RE = re.compile(r"^(\s+)([×x])(\s+)([a-z]{3,}(?:-[a-z]+)?)")
_PLAIN_RE = re.compile(r"^(\s+)([a-z]{3,}(?:-[a-z]+)?)")
_RANK_RE = re.compile(r"^(\s+)(subsp\.|ssp\.|subspecies|var\.|variety|subvar\.|f\.|forma)(\s+)([a-z]{3,}(?:-[a-z]+)?)")
_PAREN_RE = re.compile(r"^\s+\(([^)]{1,80})\)")
_CONNECTOR_RE = re.compile(r"^\s*(?:,|&|ex|et)\s+")
_TOKEN_RE = re.compile(r"^\s+([A-Z][A-Za-z.\-]{0,24})")
_FILIUS_RE = re.compile(r"^\s+f\.")


def _read_epithet(text: str, index: int):
    rest = text[index:]
    hybrid = _HYBRID_RE.match(rest)
    if hybrid and hybrid.group(4) not in _stopwords():
        return index + hybrid.end(), hybrid.group(4), True
    plain = _PLAIN_RE.match(rest)
    if not plain or plain.group(2) in _stopwords():
        return None
    return index + plain.end(), plain.group(2), False


def _read_rank(text: str, index: int):
    match = _RANK_RE.match(text[index:])
    if not match or match.group(4) in _stopwords():
        return None
    raw = match.group(2).lower()
    rank = {"ssp.": "subsp.", "subspecies": "subsp.", "variety": "var.", "forma": "f."}.get(raw, raw)
    return index + match.end(), rank, match.group(4)


def _consume_author(text: str, index: int) -> int:
    cursor, accepted = index, False
    paren = _PAREN_RE.match(text[cursor:])
    if paren and re.match(r"^[A-Z]", paren.group(1).strip()):
        cursor += paren.end()
        accepted = True
    for _ in range(8):
        rest = text[cursor:]
        connector = _CONNECTOR_RE.match(rest)
        if connector and accepted and re.match(r"^[A-Z]", rest[connector.end():]):
            cursor += connector.end()
            continue
        token = _TOKEN_RE.match(rest)
        if not token:
            break
        word = token.group(1)
        bare = word.replace(".", "")
        if not bare or bare in _sentence_words():
            break
        abbreviated = "." in word
        continuation = accepted and re.fullmatch(r"[A-Z][a-z]{1,20}", word) is not None
        if not abbreviated and not continuation:
            break
        cursor += token.end()
        accepted = True
    if accepted:
        filius = _FILIUS_RE.match(text[cursor:])
        if filius:
            cursor += filius.end()
    return cursor if accepted else index


def find_plant_names(text: str, genera: Optional[Iterable[str]] = None) -> List[dict]:
    """Find scientific plant names in ``text``.

    Returns a list of dicts with ``start``, ``end``, ``lookupName`` (genus + epithet
    [+ rank + infraspecific epithet]) and ``displayName`` (as written, incl. author).
    """
    if not text:
        return []
    genus_set = frozenset(genera) if genera is not None else load_genera()
    results = []
    position = 0
    while True:
        match = _GENUS_RE.search(text, position)
        if not match:
            break
        position = match.end()
        genus = match.group(0)
        if genus not in genus_set:
            continue
        epithet = _read_epithet(text, match.end())
        if not epithet:
            continue
        end, epithet_word, hybrid = epithet
        if end < len(text) and re.match(r"[A-Za-z]", text[end]):
            continue
        parts = [genus] + (["×"] if hybrid else []) + [epithet_word]
        rank = _read_rank(text, end)
        if rank:
            end, rank_word, rank_epithet = rank
            parts += [rank_word, rank_epithet]
        author_end = _consume_author(text, end)
        results.append(
            {
                "start": match.start(),
                "end": author_end,
                "lookupName": " ".join(parts),
                "displayName": re.sub(r"\s+", " ", text[match.start():author_end]).strip(),
            }
        )
        position = author_end
    return results
