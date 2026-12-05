from saatpilot_botanical_synonyms import find_plant_names, load_genera, normalize_query_name
from saatpilot_botanical_synonyms.api import interpret_col_match, interpret_gbif_vernacular


def test_genera_loaded():
    genera = load_genera()
    assert len(genera) > 40000 and "Nepeta" in genera


def test_find_names():
    text = "We sowed Psophocarpus tetragonolobus (L.) DC. and Nepeta cataria next to Mentha x piperita. The garden is nice."
    hits = find_plant_names(text)
    names = [h["lookupName"] for h in hits]
    assert names == ["Psophocarpus tetragonolobus", "Nepeta cataria", "Mentha × piperita"]
    assert hits[0]["displayName"] == "Psophocarpus tetragonolobus (L.) DC."


def test_rank_and_stopwords():
    hits = find_plant_names("Brassica oleracea var. capitata grows. Rosa the plant.")
    assert [h["lookupName"] for h in hits] == ["Brassica oleracea var. capitata"]


def test_normalize():
    assert normalize_query_name("  Mentha  x piperita ") == "Mentha × piperita"
    assert normalize_query_name("abc") == ""


def test_interpret_col_rejects_animals():
    payload = {"type": "exact", "usage": {"id": "X", "name": "Felis catus", "rank": "species", "status": "accepted",
               "classification": [{"rank": "kingdom", "name": "Animalia"}]}}
    assert interpret_col_match(payload) is None


def test_vernacular_filter():
    parsed = interpret_gbif_vernacular({"results": [{"language": "eng", "vernacularName": "Catnip"},
                                                    {"language": "deu", "vernacularName": "Katzenminze"},
                                                    {"vernacularName": "catmint (en)"}], "endOfRecords": True})
    assert parsed["names"] == ["catmint", "Catnip"]
