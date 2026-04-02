import pytest

from ledgerlite.dates import parse_date


def test_iso_calendar_date():
    assert parse_date("2026-03-04").isoformat() == "2026-03-04"


def test_uk_slash_date():
    assert parse_date("04/03/2026").isoformat() == "2026-03-04"


def test_unrecognised_date_raises():
    with pytest.raises(ValueError, match="unrecognised date"):
        parse_date("March 4th")
