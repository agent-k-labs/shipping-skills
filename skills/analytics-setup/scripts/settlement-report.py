#!/usr/bin/env python3
"""Offline example contract for sanitized normalized payment evidence, never a provider adapter."""
import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


def instant(value):
    if not isinstance(value, str):
        raise ValueError("timestamp missing")
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("timezone required")
    return stamp


def positive_minor(value):
    return type(value) is int and value > 0


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def valid_currency(value):
    return isinstance(value, str) and len(value) == 3 and value.isascii() and value.isalpha() and value.isupper()


def qualified(record):
    # Normalized by a real adapter only AFTER provider verification. Untrusted
    # inputs cannot be promoted to live evidence by this reference script.
    return (record.get("verified") is True and record.get("provider_backed") is True
            and record.get("live") is True and positive_minor(record.get("amount_minor"))
            and valid_currency(record.get("currency"))
            and all(nonempty(record.get(key)) for key in ("provider", "account", "payment_key", "actor")))


def identity(record, key):
    return (record["provider"], record["account"], record[key])


def add_unique(records, rejected, key, row, comparison):
    if key in rejected:
        return
    if key not in records:
        records[key] = row
    elif comparison(records[key]) != comparison(row):
        # Conflicting assertions are not evidence. Do not choose a convenient
        # one; remove both and flag the conflict for reconciliation.
        records.pop(key, None)
        rejected.add(key)


def payment_signature(row):
    return tuple(row.get(k) for k in ("actor", "amount_minor", "currency", "experiment", "relation", "prior_paid", "at"))


def refund_signature(row):
    return tuple(row.get(k) for k in ("payment_key", "actor", "amount_minor", "currency", "experiment", "at"))


def summarize(fixture):
    """Count scoped synthetic fixture evidence; no reads other than the fixture."""
    scope = fixture["scope"]
    start, end = instant(scope["start"]), instant(scope["end"])
    if start >= end:
        raise ValueError("empty scope")
    if not all(nonempty(scope.get(key)) for key in ("provider", "account", "experiment")):
        raise ValueError("missing scope")
    settlements, refunds = {}, {}
    conflicts, refund_conflicts = set(), set()
    diagnostic = Counter()
    rejected = 0
    for record in fixture["records"]:
        if any(record.get(key) != scope[key] for key in ("provider", "account", "experiment")):
            continue
        if not start <= instant(record["at"]) < end:
            continue
        kind = record.get("kind")
        if kind not in ("settlement", "refund"):
            diagnostic[kind or "unknown"] += 1
            continue
        if not qualified(record):
            rejected += 1
            continue
        if kind == "settlement":
            add_unique(settlements, conflicts, identity(record, "payment_key"), record, payment_signature)
        else:
            if not nonempty(record.get("refund_key")):
                rejected += 1
                continue
            add_unique(refunds, refund_conflicts, identity(record, "refund_key"), record, refund_signature)
    # Gross by currency; every positive live provider-backed receipt, including
    # founder/friend payments, shown separately from stranger qualification.
    gross, refund_total = Counter(), Counter()
    refunded_by_payment = defaultdict(int)
    first_qualified = {}
    for key, row in settlements.items():
        gross[row["currency"]] += row["amount_minor"]
        if row.get("relation") == "unrelated" and row.get("prior_paid") is False:
            prior = first_qualified.get(row["actor"])
            if prior is None or instant(row["at"]) < instant(prior["at"]):
                first_qualified[row["actor"]] = row
    orphan_refunds = 0
    grouped_refunds = defaultdict(list)
    for key, row in refunds.items():
        ref = identity(row, "payment_key")
        original = settlements.get(ref)
        if (not original or row["currency"] != original["currency"]
                or row["actor"] != original["actor"] or instant(row["at"]) < instant(original["at"])):
            orphan_refunds += 1
            continue
        grouped_refunds[ref].append(row)
    over_refunds = 0
    for ref, rows in grouped_refunds.items():
        amount = sum(row["amount_minor"] for row in rows)
        original = settlements[ref]
        if amount > original["amount_minor"]:
            over_refunds += 1
            continue
        refunded_by_payment[ref] = amount
        refund_total[original["currency"]] += amount
    qualified_rows = list(first_qualified.values())
    complete = not (conflicts or refund_conflicts or orphan_refunds or over_refunds)
    return {
        "scope": scope,
        "diagnostic_records": dict(sorted(diagnostic.items())),
        "rejected_unverified_or_nonpositive": rejected,
        "distinct_positive_live_settlements": len(settlements),
        "qualified_first_strangers": len(qualified_rows),
        "qualified_first_dates": sorted(row["at"] for row in qualified_rows),
        "qualified_first_fully_refunded": sum(refunded_by_payment[identity(row, "payment_key")] == row["amount_minor"]
                                               for row in qualified_rows),
        "gross_minor_by_currency": dict(sorted(gross.items())),
        "refund_minor_by_currency": dict(sorted(refund_total.items())),
        "net_minor_by_currency": {currency: gross[currency] - refund_total[currency] for currency in sorted(gross)},
        "payment_conflicts": len(conflicts),
        "refund_conflicts": len(refund_conflicts),
        "orphan_refunds": orphan_refunds,
        "over_refunds": over_refunds,
        "complete": complete,
        "evidence": "synthetic fixture only; counts are not live payment proof",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    args = parser.parse_args()
    fixture = json.loads(args.fixture.read_text())
    if fixture.get("synthetic") is not True:
        parser.error("only synthetic fixture records accepted")
    result = summarize(fixture)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["complete"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
