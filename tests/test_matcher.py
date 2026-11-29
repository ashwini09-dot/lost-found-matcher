from matcher import normalize, get_keywords, match_reports


def make(report_id, category, description, location):
    return {"id": report_id, "category": category,
            "description": description, "location": location}


def test_normalize_cleans_text():
    assert normalize("  Metro   STATION!! ") == "metro station"


def test_keywords_ignore_stopwords():
    assert get_keywords("The black wallet of Ram") == {"black", "wallet", "ram"}


def test_pdf_sample_scores_90():
    lost = make("L101", "Electronics", "Black wireless earbuds", "Metro Station")
    found = make("F205", "Electronics", "Black wireless earbuds case", "Metro Station")
    result = match_reports(lost, found)
    assert result["score"] == 90
    assert result["keyword_match"] == "Partial"
    assert result["category_match"] is True
    assert result["location_match"] is True


def test_unrelated_items_score_zero():
    lost = make("L101", "Electronics", "Black wireless earbuds", "Metro Station")
    other = make("F300", "Wallet", "Brown leather wallet", "Library")
    assert match_reports(lost, other)["score"] == 0


def test_different_location_loses_30_points():
    lost = make("L101", "Electronics", "Black wireless earbuds", "Metro Station")
    found = make("F205", "Electronics", "Black wireless earbuds case", "Bus Stop")
    assert match_reports(lost, found)["score"] == 60


def test_casing_and_spaces_do_not_matter():
    lost = make("L1", "electronics", "BLACK  earbuds", "  metro station ")
    found = make("F1", "Electronics", "black earbuds", "Metro Station")
    assert match_reports(lost, found)["score"] == 100