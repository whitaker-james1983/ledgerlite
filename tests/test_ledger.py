from ledgerlite.ledger import balances, parse_ledger

SAMPLE = """
2026-07-01 | tesco | groceries | -82.40
2026-07-03 | acme ltd | income:consulting | 2400.00

# a comment line
2026-07-04 | tesco | groceries | -17.10
"""


def test_parse_skips_blanks_and_comments():
    entries = parse_ledger(SAMPLE)
    assert len(entries) == 3
    assert entries[0].payee == "tesco"


def test_balances_sum_per_account():
    totals = balances(parse_ledger(SAMPLE))
    assert totals["groceries"] == -99.50
    assert totals["income:consulting"] == 2400.00


def test_payee_whitespace_normalised():
    entries = parse_ledger("2026-07-01 |   tesco    extra | groceries | -1.00\n")
    assert entries[0].payee == "tesco extra"
