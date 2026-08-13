import pytest

from ledgerlite.dates import parse_date


def test_iso_calendar_date():
    assert parse_date("2026-03-04").isoformat() == "2026-03-04"


def test_uk_slash_date():
    assert parse_date("04/03/2026").isoformat() == "2026-03-04"


def test_unrecognised_date_raises():
    with pytest.raises(ValueError, match="unrecognised date"):
        parse_date("March 4th")


def test_iso_week_date():
    assert parse_date("2026-W32-3").isoformat() == "2026-08-05"


def test_iso_week_date_year_boundary():
    # 2025-W52-7 is the Sunday of the last ISO week of 2025.
    assert parse_date("2025-W52-7").isoformat() == "2025-12-28"
