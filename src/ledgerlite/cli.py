"""Command-line interface."""

import argparse
from pathlib import Path

from ledgerlite import __version__
from ledgerlite.ledger import balances, parse_ledger
from ledgerlite.report import format_balance_report

DEFAULT_LEDGER = Path.home() / ".ledger" / "main.ledger"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ledgerlite",
        description="Plain-text bookkeeping: parse a ledger file and report balances.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "--file",
        type=Path,
        default=DEFAULT_LEDGER,
        help="ledger file (default: ~/.ledger/main.ledger)",
    )
    parser.add_argument("--account", help="restrict the report to one account")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    text = args.file.read_text(encoding="utf-8")
    entries = parse_ledger(text)
    print(format_balance_report(balances(entries), account=args.account))
    return 0
