"""Command line interface: ``saatpilot-synonyms``."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .api import LookupError_, lookup_taxon
from .detect import find_plant_names
from .format import format_record


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="saatpilot-synonyms",
        description="Botanical synonyms (Catalogue of Life) and English common names (GBIF) for scientific plant "
        "names. By SaatPilot - https://www.saatpilot.de",
    )
    parser.add_argument("names", nargs="*", help='scientific plant names, e.g. "Nepeta cataria"')
    parser.add_argument("-m", "--mode", choices=["synonyms", "vernacular", "both"], default="both")
    parser.add_argument("-l", "--lang", choices=["en", "de", "fr", "es", "it", "nl"], default="en", help="output label language (unknown codes fall back to English)")
    parser.add_argument("--json", action="store_true", help="print raw JSON records")
    parser.add_argument("--find", metavar="FILE", help="detect plant names in a text file ('-' for stdin)")
    parser.add_argument("--lookup-found", action="store_true", help="with --find: also look up every detected name")
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)

    names = list(args.names)
    if args.find:
        text = sys.stdin.read() if args.find == "-" else open(args.find, encoding="utf-8").read()
        found = find_plant_names(text)
        if not args.lookup_found:
            if args.json:
                print(json.dumps(found, ensure_ascii=False, indent=2))
            else:
                for item in found:
                    print(f"{item['start']}\t{item['lookupName']}\t{item['displayName']}")
            return 0
        names += list(dict.fromkeys(item["lookupName"] for item in found))
    if not names:
        parser.print_help()
        return 2
    status = 0
    records = []
    for name in names:
        try:
            record = lookup_taxon(name)
        except LookupError_ as error:
            print(f"{name}: network error ({error})", file=sys.stderr)
            status = 1
            continue
        if not record.get("found"):
            status = status or 3
        records.append(record)
        if not args.json:
            print(format_record(record, args.mode, args.lang))
            print()
    if args.json:
        print(json.dumps(records if len(records) != 1 else records[0], ensure_ascii=False, indent=2))
    return status


if __name__ == "__main__":
    sys.exit(main())
