import ledgerlite.cli as cli

EXPECTED_HELP = """usage: ledgerlite [-h] [--version] [--file FILE] [--account ACCOUNT]

Plain-text bookkeeping: parse a ledger file and report balances.

options:
  -h, --help         show this help message and exit
  --version          show program's version number and exit
  --file FILE        ledger file (default: ~/.ledger/main.ledger)
  --account ACCOUNT  restrict the report to one account
"""


def test_help_snapshot(capsys):
    try:
        cli.main(["--help"])
    except SystemExit as exc:
        assert exc.code == 0
    assert capsys.readouterr().out == EXPECTED_HELP


def test_version(capsys):
    try:
        cli.main(["--version"])
    except SystemExit as exc:
        assert exc.code == 0
    assert capsys.readouterr().out.startswith("ledgerlite ")
