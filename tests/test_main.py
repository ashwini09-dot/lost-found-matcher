import pytest
from main import (create_report, search_reports, update_status,
                  get_open_reports, generate_id, find_matches)


def sample_reports():
    return [
        create_report("L101", "lost", "Electronics", "Black wireless earbuds", "Metro Station", "2026-09-15"),
        create_report("F101", "found", "Electronics", "Black wireless earbuds case", "Metro Station", "2026-09-15"),
        create_report("F102", "found", "Wallet", "Brown leather wallet", "Library", "2026-09-14"),
    ]


# ---- validation ----
def test_empty_category_rejected():
    with pytest.raises(ValueError):
        create_report("L1", "lost", "", "Wallet", "Library", "2026-09-15")


def test_impossible_date_rejected():
    with pytest.raises(ValueError):
        create_report("L1", "lost", "Wallet", "Brown", "Library", "2026-02-30")


def test_wrong_date_format_rejected():
    with pytest.raises(ValueError):
        create_report("L1", "lost", "Wallet", "Brown", "Library", "15-09-2026")


def test_future_date_rejected():
    with pytest.raises(ValueError):
        create_report("L1", "lost", "Wallet", "Brown", "Library", "2099-01-01")


def test_invalid_type_rejected():
    with pytest.raises(ValueError):
        create_report("L1", "stolen", "Wallet", "Brown", "Library", "2026-09-15")


def test_new_report_starts_open():
    r = create_report("L1", "lost", "Wallet", "Brown", "Library", "2026-09-15")
    assert r["status"] == "Open"


# ---- search ----
def test_search_by_category():
    assert len(search_reports(sample_reports(), category="electronics")) == 2


def test_search_by_partial_location():
    assert len(search_reports(sample_reports(), location="metro")) == 2


def test_search_no_filters_returns_all():
    assert len(search_reports(sample_reports())) == 3


# ---- status ----
def test_update_status_and_open_list():
    reports = sample_reports()
    update_status(reports, "L101", "matched")
    open_ids = [r["id"] for r in get_open_reports(reports)]
    assert "L101" not in open_ids
    assert len(open_ids) == 2


def test_invalid_status_rejected():
    with pytest.raises(ValueError):
        update_status(sample_reports(), "L101", "lost")


def test_unknown_report_rejected():
    with pytest.raises(ValueError):
        update_status(sample_reports(), "L999", "Returned")


# ---- ids and matching ----
def test_generate_id_increments():
    assert generate_id([], "lost") == "L101"
    assert generate_id(sample_reports(), "found") == "F103"


def test_find_matches_returns_best_first():
    matches = find_matches(sample_reports(), "L101")
    assert len(matches) == 1
    assert matches[0]["found_id"] == "F101"


def test_matched_report_is_excluded():
    reports = sample_reports()
    update_status(reports, "L101", "Matched")
    assert find_matches(reports, "F101") == []