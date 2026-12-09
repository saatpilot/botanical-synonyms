"""Catalogue of Life + GBIF lookup, a Python port of the SaatPilot browser extension's api.js.

Only the queried plant name is sent to api.catalogueoflife.org and api.gbif.org.
Standard library only (urllib), so the module can be vendored into LibreOffice and QGIS plugins.
"""

from __future__ import annotations

import json
import re
import unicodedata
import urllib.parse
import urllib.request
from typing import Any, Callable, Dict, List, Optional

COL_DATASET = "3LR"
COL_ORIGIN = "https://api.catalogueoflife.org"
GBIF_ORIGIN = "https://api.gbif.org/v1"
USER_AGENT = "saatpilot-botanical-synonyms/1.1 (+https://www.saatpilot.de)"
TIMEOUT = 15

ACCEPTED_STATUSES = {"accepted", "provisionally accepted"}
USABLE_RANKS = {
    "species", "subspecies", "variety", "subvariety", "form", "forma",
    "infraspecific name", "infrasubspecific name",
}
GOOD_MATCH = {"exact", "variant"}
GBIF_RANKS = {"SPECIES", "SUBSPECIES", "VARIETY", "FORM", "SUBVARIETY"}

Fetcher = Callable[[str], Any]


class LookupError_(RuntimeError):
    """Raised when both data sources fail with a network/HTTP error."""


def _default_fetch(url: str) -> Any:
    if not isinstance(url, str) or not url.startswith("https://"):
        raise LookupError_("Refusing a non-HTTPS URL")
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:  # noqa: S310  # nosec B310
        return json.loads(response.read().decode("utf-8"))


def _join(name: str, authorship: str) -> str:
    return " ".join(part for part in (name, authorship) if part)


def normalize_query_name(name: Any) -> str:
    if not isinstance(name, str):
        return ""
    value = unicodedata.normalize("NFKC", name).strip()
    value = re.sub(r"\s+", " ", value)
    value = re.sub(r" x ", " × ", value, flags=re.IGNORECASE)
    if len(value) < 5 or len(value) > 180:
        return ""
    return value


def _rank_name(classification: list, rank: str) -> str:
    for item in classification or []:
        if str(item.get("rank") or "").lower() == rank:
            return item.get("name") or ""
    return ""


def _accepted_parent(classification: list) -> Optional[dict]:
    for item in classification or []:
        rank = str(item.get("rank") or "").lower()
        status = str(item.get("status") or "").lower()
        if rank not in USABLE_RANKS or status not in ACCEPTED_STATUSES:
            continue
        if not item.get("id") or not item.get("name"):
            continue
        return {
            "id": str(item["id"]),
            "name": item["name"],
            "authorship": item.get("authorship") or "",
            "label": item.get("label") or _join(item["name"], item.get("authorship") or ""),
            "status": status,
            "rank": rank,
        }
    return None


def interpret_col_match(payload: Any) -> Optional[dict]:
    if not isinstance(payload, dict):
        return None
    match_type = str(payload.get("type") or "").lower()
    if match_type not in GOOD_MATCH:
        return None
    usage = payload.get("usage")
    if not isinstance(usage, dict) or not isinstance(usage.get("name"), str):
        return None
    rank = str(usage.get("rank") or "").lower()
    if rank not in USABLE_RANKS:
        return None
    classification = usage.get("classification") if isinstance(usage.get("classification"), list) else []
    if _rank_name(classification, "kingdom") != "Plantae":
        return None
    status = str(usage.get("status") or "").lower()
    matched = {
        "id": str(usage.get("id") or ""),
        "name": usage["name"],
        "authorship": usage.get("authorship") or "",
        "label": usage.get("label") or _join(usage["name"], usage.get("authorship") or ""),
        "status": status,
        "rank": rank,
    }
    if not matched["id"] or not matched["name"]:
        return None
    accepted = dict(matched) if status in ACCEPTED_STATUSES else _accepted_parent(classification)
    if not accepted:
        return None
    return {
        "source": "col",
        "matchType": match_type,
        "matched": matched,
        "accepted": accepted,
        "family": _rank_name(classification, "family"),
    }


_SYN_NAME_RE = re.compile(r"^[A-ZÀ-ÖØ-Þ][A-Za-zà-öø-ÿ×.\- ]+$")


def _normalize_synonym(raw: Any, kind: str) -> Optional[dict]:
    if not isinstance(raw, dict):
        return None
    name_obj = raw.get("name") if isinstance(raw.get("name"), dict) else None
    if name_obj is not None:
        name = name_obj.get("scientificName") or ""
    elif isinstance(raw.get("name"), str):
        name = raw["name"]
    else:
        name = raw.get("canonicalName") or ""
    if not _SYN_NAME_RE.match(name):
        return None
    authorship = (name_obj or {}).get("authorship") or raw.get("authorship") or ""
    status = str(raw.get("status") or raw.get("taxonomicStatus") or "synonym").lower().replace("_", " ")
    ident = raw.get("id") or raw.get("key")
    return {
        "name": name,
        "authorship": authorship,
        "label": raw.get("label") or raw.get("scientificName") or _join(name, authorship),
        "status": status,
        "rank": str((name_obj or {}).get("rank") or raw.get("rank") or "").lower(),
        "kind": kind,
        "id": str(ident) if ident else "",
    }


def _dedupe_synonyms(items: List[dict]) -> List[dict]:
    by_name: Dict[str, dict] = {}

    def score(entry: dict) -> int:
        return (2 if entry["kind"] == "homotypic" else 0) + (1 if entry["authorship"] else 0)

    for item in items:
        if not item or not item.get("name"):
            continue
        key = item["name"].lower()
        previous = by_name.get(key)
        if previous is None or score(item) > score(previous):
            by_name[key] = item
    order = {"homotypic": 0, "heterotypic": 1}
    return sorted(by_name.values(), key=lambda e: (order.get(e["kind"], 2), e["name"].lower()))


def interpret_col_synonyms(payload: Any) -> List[dict]:
    if not isinstance(payload, dict):
        return []
    items = []
    for kind in ("homotypic", "heterotypic"):
        for raw in payload.get(kind) or []:
            item = _normalize_synonym(raw, kind)
            if item:
                items.append(item)
    return _dedupe_synonyms(items)


def _gbif_score(candidate: dict) -> float:
    if not candidate:
        return -1
    if str(candidate.get("matchType") or "").upper() != "EXACT":
        return -1
    if str(candidate.get("rank") or "").upper() not in GBIF_RANKS:
        return -1
    if candidate.get("kingdom") and candidate.get("kingdom") != "Plantae":
        return -1
    confidence = float(candidate.get("confidence") or 0)
    return confidence if confidence >= 90 else -1


def interpret_gbif_match(payload: Any) -> Optional[dict]:
    if not isinstance(payload, dict):
        return None
    candidates = ([payload] if payload.get("usageKey") else []) + list(payload.get("alternatives") or [])
    best, best_score = None, -1.0
    for candidate in candidates:
        score = _gbif_score(candidate)
        if score > best_score:
            best, best_score = candidate, score
    if best is None:
        return None
    status = str(best.get("status") or "").upper()
    synonym = "SYNONYM" in status
    accepted_key = best.get("acceptedUsageKey") if synonym and best.get("acceptedUsageKey") else best.get("usageKey")
    if synonym:
        accepted_name = best.get("accepted") or best.get("species") or best.get("canonicalName") or ""
    else:
        accepted_name = best.get("canonicalName") or best.get("species") or ""
    return {
        "usageKey": best.get("usageKey"),
        "acceptedUsageKey": accepted_key,
        "status": status.lower().replace("_", " "),
        "rank": str(best.get("rank") or "").lower(),
        "canonicalName": best.get("canonicalName") or "",
        "scientificName": best.get("scientificName") or "",
        "acceptedName": accepted_name,
        "family": best.get("family") or "",
        "confidence": best_score,
    }


def _tidy_english(value: str) -> str:
    value = re.sub(r"\s+\((en|eng|english)\)\s*$", "", str(value or ""), flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", value).strip()


def _name_score(name: str) -> int:
    letters = [c for c in name if c.isascii() and c.isalpha()]
    if not letters:
        return 0
    upper = sum(1 for c in letters if c.isupper())
    hyphens = name.count("-")
    if upper == len(letters):
        return 1 - hyphens
    return 2 + upper - hyphens


def _english_key(name: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"-+", " ", name.lower())).strip()


def _dedupe_english(names: List[str]) -> List[str]:
    by_key: Dict[str, str] = {}
    for name in names:
        key = _english_key(name)
        previous = by_key.get(key)
        if previous is None or _name_score(name) > _name_score(previous):
            by_key[key] = name
    return sorted(by_key.values(), key=str.lower)


def interpret_gbif_vernacular(payload: Any) -> dict:
    results = payload.get("results") if isinstance(payload, dict) and isinstance(payload.get("results"), list) else []
    names = []
    for row in results:
        language = str(row.get("language") or "").lower()
        original = str(row.get("vernacularName") or "").strip()
        tagged = re.match(r"^(.*)\s+\(([A-Za-z]{2,8})\)$", original)
        tag = tagged.group(2).lower() if tagged else ""
        if language in ("en", "eng", "english") or tag in ("en", "eng", "english"):
            name = _tidy_english(original)
            if name:
                names.append(name)
    return {"names": _dedupe_english(names), "endOfRecords": bool(isinstance(payload, dict) and payload.get("endOfRecords"))}


def _links(col_id: str, gbif_key: Any) -> List[dict]:
    links = []
    if col_id and re.fullmatch(r"[A-Za-z0-9]+", str(col_id)):
        links.append({"source": "COL", "url": "https://www.catalogueoflife.org/data/taxon/" + str(col_id)})
    if gbif_key and re.fullmatch(r"\d+", str(gbif_key)):
        links.append({"source": "GBIF", "url": "https://www.gbif.org/species/" + str(gbif_key)})
    return links


def _vernacular_names(usage_key: Any, fetch: Fetcher) -> List[str]:
    names: List[str] = []
    offset = 0
    for _ in range(8):
        payload = fetch(f"{GBIF_ORIGIN}/species/{usage_key}/vernacularNames?limit=300&offset={offset}")
        parsed = interpret_gbif_vernacular(payload)
        names.extend(parsed["names"])
        count = len(payload.get("results") or []) if isinstance(payload, dict) else 0
        if parsed["endOfRecords"] or count == 0:
            break
        offset += count
    return _dedupe_english(names)


def _gbif_match_url(name: str) -> str:
    return f"{GBIF_ORIGIN}/species/match?verbose=true&kingdom=Plantae&name=" + urllib.parse.quote(name, safe="")


def _gbif_vernacular_for(accepted_name: str, fetch: Fetcher) -> dict:
    try:
        parsed = interpret_gbif_match(fetch(_gbif_match_url(accepted_name)))
        if not parsed:
            return {"names": [], "usageKey": None}
        key = parsed["acceptedUsageKey"] or parsed["usageKey"]
        return {"names": _vernacular_names(key, fetch), "usageKey": key}
    except Exception:  # noqa: BLE001 - English names are optional
        return {"names": [], "usageKey": None}


def _without_accepted(synonyms: List[dict], accepted_name: str) -> List[dict]:
    key = str(accepted_name or "").lower()
    return [s for s in synonyms if s["name"].lower() != key][:500]


def _lookup_col(query: str, fetch: Fetcher) -> Optional[dict]:
    match_url = f"{COL_ORIGIN}/dataset/{COL_DATASET}/match/nameusage?q=" + urllib.parse.quote(query, safe="")
    interpreted = interpret_col_match(fetch(match_url))
    if not interpreted:
        return None
    accepted = interpreted["accepted"]
    syn_url = f"{COL_ORIGIN}/dataset/{COL_DATASET}/taxon/" + urllib.parse.quote(accepted["id"], safe="") + "/synonyms"
    synonyms = _without_accepted(interpret_col_synonyms(fetch(syn_url)), accepted["name"])
    gbif = _gbif_vernacular_for(accepted["name"], fetch)
    return {
        "found": True,
        "query": query,
        "source": "col",
        "matchedName": interpreted["matched"]["label"],
        "matchedStatus": interpreted["matched"]["status"],
        "acceptedName": accepted["label"],
        "acceptedStatus": accepted["status"],
        "acceptedId": accepted["id"],
        "rank": accepted["rank"],
        "family": interpreted["family"],
        "synonyms": synonyms,
        "englishNames": gbif["names"],
        "links": _links(accepted["id"], gbif["usageKey"]),
    }


def _lookup_gbif(query: str, fetch: Fetcher) -> Optional[dict]:
    parsed = interpret_gbif_match(fetch(_gbif_match_url(query)))
    if not parsed or not parsed["acceptedUsageKey"]:
        return None
    items: List[dict] = []
    offset = 0
    for _ in range(5):
        payload = fetch(f"{GBIF_ORIGIN}/species/{parsed['acceptedUsageKey']}/synonyms?limit=1000&offset={offset}")
        results = payload.get("results") or [] if isinstance(payload, dict) else []
        for raw in results:
            item = _normalize_synonym(
                {
                    "name": raw.get("canonicalName") or "",
                    "authorship": "",
                    "label": raw.get("scientificName") or raw.get("canonicalName") or "",
                    "status": raw.get("taxonomicStatus") or "synonym",
                    "rank": raw.get("rank"),
                    "id": raw.get("key"),
                },
                "heterotypic",
            )
            if item:
                items.append(item)
        if (isinstance(payload, dict) and payload.get("endOfRecords")) or not results:
            break
        offset += len(results)
    accepted_label = parsed["acceptedName"] or parsed["canonicalName"]
    return {
        "found": True,
        "query": query,
        "source": "gbif",
        "matchedName": parsed["scientificName"] or parsed["canonicalName"],
        "matchedStatus": parsed["status"],
        "acceptedName": accepted_label,
        "acceptedStatus": "accepted" if "synonym" in parsed["status"] else parsed["status"],
        "acceptedId": "",
        "rank": parsed["rank"],
        "family": parsed["family"],
        "synonyms": _without_accepted(_dedupe_synonyms(items), accepted_label),
        "englishNames": _vernacular_names(parsed["acceptedUsageKey"], fetch),
        "links": _links("", parsed["acceptedUsageKey"]),
    }


def lookup_taxon(scientific_name: str, fetch: Optional[Fetcher] = None) -> dict:
    """Look up a scientific plant name.

    Returns a dict with ``found`` plus, when found: ``acceptedName``, ``acceptedStatus``,
    ``matchedName``, ``matchedStatus``, ``rank``, ``family``, ``synonyms`` (list of dicts),
    ``englishNames`` (list of str), ``links`` and ``source`` ("col" or "gbif").
    Raises :class:`LookupError_` if the data sources are unreachable.
    """
    fetch = fetch or _default_fetch
    query = normalize_query_name(scientific_name)
    if not query:
        return {"found": False, "query": scientific_name if isinstance(scientific_name, str) else ""}
    col_error: Optional[Exception] = None
    try:
        record = _lookup_col(query, fetch)
        if record:
            return record
    except Exception as error:  # noqa: BLE001
        col_error = error
    try:
        record = _lookup_gbif(query, fetch)
        if record:
            return record
    except Exception as error:  # noqa: BLE001
        raise LookupError_(str(col_error or error)) from (col_error or error)
    if col_error:
        raise LookupError_(str(col_error)) from col_error
    return {"found": False, "query": query}
