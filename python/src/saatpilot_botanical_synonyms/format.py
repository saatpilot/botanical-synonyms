"""Plain-text formatting of lookup records (shared by CLI, LibreOffice and QGIS ports)."""

from __future__ import annotations

from typing import List

HOMEPAGE = "https://www.saatpilot.de"

LABELS = {
    "en": {
        "accepted": "Accepted name", "status": "Status", "family": "Family", "matched": "Matched name",
        "synonyms": "Synonyms", "english": "English common names", "none_syn": "No synonyms recorded.",
        "none_en": "No English common names at GBIF.", "not_found": "No plant entry in Catalogue of Life or GBIF.",
        "sources": "Sources", "by": "SaatPilot botanical synonyms - " + HOMEPAGE,
    },
    "de": {
        "accepted": "Akzeptierter Name", "status": "Status", "family": "Familie", "matched": "Gefundener Name",
        "synonyms": "Synonyme", "english": "Englische Trivialnamen", "none_syn": "Keine Synonyme verzeichnet.",
        "none_en": "Keine englischen Trivialnamen bei GBIF.",
        "not_found": "Kein Pflanzeneintrag im Catalogue of Life oder bei GBIF.",
        "sources": "Quellen", "by": "SaatPilot botanical synonyms - " + HOMEPAGE,
    },
}


def format_record(record: dict, mode: str = "both", lang: str = "en", limit: int = 0) -> str:
    """Render a lookup record as text. ``mode`` is "synonyms", "vernacular" or "both"."""
    t = LABELS.get(lang, LABELS["en"])
    if not record.get("found"):
        return f"{record.get('query', '')}\n{t['not_found']}\n\n{t['by']}"
    lines: List[str] = [f"{t['accepted']}: {record['acceptedName']}"]
    if record.get("matchedName") and record.get("matchedStatus") not in ("accepted", "provisionally accepted"):
        lines.append(f"{t['matched']}: {record['matchedName']} ({record.get('matchedStatus', '')})")
    lines.append(f"{t['status']}: {record.get('acceptedStatus', '')}")
    if record.get("family"):
        lines.append(f"{t['family']}: {record['family']}")
    if mode in ("synonyms", "both"):
        syns = record.get("synonyms") or []
        shown = syns[:limit] if limit else syns
        lines.append("")
        lines.append(f"{t['synonyms']} ({len(syns)}):")
        lines.extend(("  = " if s["kind"] == "homotypic" else "  - ") + s["label"] for s in shown)
        if limit and len(syns) > limit:
            lines.append(f"  … (+{len(syns) - limit})")
        if not syns:
            lines.append("  " + t["none_syn"])
    if mode in ("vernacular", "both"):
        names = record.get("englishNames") or []
        lines.append("")
        lines.append(f"{t['english']} ({len(names)}):")
        lines.append("  " + (", ".join(names) if names else t["none_en"]))
    if record.get("links"):
        lines.append("")
        lines.append(t["sources"] + ": " + "  ".join(link["url"] for link in record["links"]))
    lines.append("")
    lines.append(t["by"])
    return "\n".join(lines)
