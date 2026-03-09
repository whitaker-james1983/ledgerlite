"""Date parsing for ledger entries."""

from datetime import date, datetime

_FORMATS = ("%Y-%m-%d", "%d/%m/%Y")


def parse_date(text: str) -> date:
    """Parse a ledger date string.

    Accepts ISO calendar dates (2026-03-04) and UK slash dates (04/03/2026).
    """
    text = text.strip()
    for fmt in _FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"unrecognised date: {text!r}")
