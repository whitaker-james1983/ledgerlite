"""Balance report formatting."""


def format_balance_report(totals: dict[str, float], account: str | None = None) -> str:
    if account is not None:
        if account not in totals:
            raise KeyError(f"no such account: {account}")
        totals = {account: totals[account]}
    width = max((len(name) for name in totals), default=0)
    lines = [f"{name:<{width}}  {total:>10.2f}" for name, total in sorted(totals.items())]
    return "\n".join(lines) if lines else "(no entries)"
