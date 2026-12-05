"""Live tests against api.catalogueoflife.org and api.gbif.org."""
import json
import subprocess
import sys

from saatpilot_botanical_synonyms import lookup_taxon


def test_nepeta_cataria():
    record = lookup_taxon("Nepeta cataria")
    assert record["found"] is True
    assert record["acceptedName"].startswith("Nepeta cataria")
    assert record["family"] == "Lamiaceae"
    assert len(record["synonyms"]) > 3
    assert any("catnip" in n.lower() for n in record["englishNames"])


def test_synonym_resolves_to_accepted():
    record = lookup_taxon("Lycopersicon esculentum")
    assert record["found"] is True
    assert record["acceptedName"].startswith("Solanum lycopersicum")


def test_not_found():
    assert lookup_taxon("Xyzzyplant imaginaria")["found"] is False


def test_cli_json():
    out = subprocess.run([sys.executable, "-m", "saatpilot_botanical_synonyms", "--json", "Nepeta cataria"],
                         capture_output=True, text=True, check=True).stdout
    assert json.loads(out)["family"] == "Lamiaceae"
