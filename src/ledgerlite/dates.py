"""Date parsing for ledger entries."""

import re
from datetime import date, datetime, timedelta

_FORMATS = ("%Y-%m-%d", "%d/%m/%Y")

_WEEK_DATE = re.compile(r"^(\d{4})-W(\d{2})-(\d)$")


def parse_date(text: str) -> date:
    """Parse a ledger date string.

    Accepts ISO calendar dates (2026-03-04), UK slash dates (04/03/2026), and
    ISO week dates (2026-W32-3, resolved by the ISO week-one rule).
    """
    text = text.strip()
    week = _WEEK_DATE.match(text)
    if week:
        year, week_no, weekday = (int(g) for g in week.groups())
        jan4 = date(year, 1, 4)
        week_one_monday = jan4 - timedelta(days=jan4.isoweekday() - 1)
        return week_one_monday + timedelta(weeks=week_no - 1, days=weekday - 1)
    for fmt in _FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"unrecognised date: {text!r}")
