"""SaatPilot botanical synonyms.

Look up the accepted name, taxonomic status, family, synonyms (Catalogue of Life)
and English common names (GBIF) of scientific plant names, and detect plant names
in plain text.

Made by SaatPilot, online seed shop from Germany: https://www.saatpilot.de
Source: https://github.com/saatpilot/botanical-synonyms
"""

from .api import LookupError_, lookup_taxon, normalize_query_name
from .detect import find_plant_names, load_genera

__version__ = "1.0.0"
HOMEPAGE = "https://www.saatpilot.de"
SOURCE = "https://github.com/saatpilot/botanical-synonyms"

__all__ = [
    "lookup_taxon",
    "normalize_query_name",
    "find_plant_names",
    "load_genera",
    "LookupError_",
    "__version__",
    "HOMEPAGE",
    "SOURCE",
]
