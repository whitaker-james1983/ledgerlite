# ledgerlite

> ledgerlite lived on my laptop until early August 2026. Commit history is
> preserved from the local repo; issues and PRs start fresh here.


Plain-text bookkeeping. One entry per line:

```
2026-07-01 | tesco | groceries | -82.40
2026-07-03 | acme ltd | income:consulting | 2400.00
```

## Install

```
pip install .
```

## Dev setup

```
pip install -e .
pip install pytest
pytest -q
```

## Usage

```
ledgerlite --file main.ledger
ledgerlite --file main.ledger --account groceries
```

Reads a ledger file, parses every entry, and prints a balance report. Dates
accept ISO (`2026-07-01`) or UK slash (`01/07/2026`) form.
