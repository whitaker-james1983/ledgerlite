"""Ledger file parsing and balances."""

from dataclasses import dataclass
from datetime import date

from ledgerlite.dates import parse_date


@dataclass(frozen=True)
class Entry:
    when: date
    payee: str
    account: str
    amount: float


def parse_line(line: str, lineno: int) -> Entry | None:
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    parts = [" ".join(p.split()) for p in line.split("|")]
    if len(parts) != 4:
        raise ValueError(f"line {lineno}: expected 4 fields, got {len(parts)}")
    when = parse_date(parts[0])
    return Entry(when=when, payee=parts[1], account=parts[2], amount=float(parts[3]))


def parse_ledger(text: str) -> list[Entry]:
    entries = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        entry = parse_line(line, lineno)
        if entry is not None:
            entries.append(entry)
    return entries


def balances(entries: list[Entry]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for entry in entries:
        totals[entry.account] = totals.get(entry.account, 0.0) + entry.amount
    return totals
