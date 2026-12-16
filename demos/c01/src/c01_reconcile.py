"""C01: apply approved configuration changes while preserving local decisions.

Uses synthetic flat records to propose changes and check a supplied result.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

MISSING = object()


def _valid(record):
    return isinstance(record, dict) and all(
        isinstance(key, str) and bool(key.strip())
        and (value is None or type(value) in (str, int, bool))
        for key, value in record.items()
    )


def _same(left, right):
    return type(left) is type(right) and left == right


def _display(value):
    return {"present": False} if value is MISSING else {"present": True, "value": value}


def reconcile(baseline, destination, approved):
    """Compare the last accepted configuration with the approved revision.

    Preserve local changes unless they conflict with an approved change to the
    same field. Any conflict blocks the entire proposed merge.
    """
    if not all(_valid(record) for record in (baseline, destination, approved)):
        return {"status": "INVALID_INPUT", "changes": [], "conflicts": [], "candidate": None}

    candidate = dict(destination)
    changes, conflicts = [], []
    for key in sorted(baseline.keys() | approved.keys()):
        before = baseline.get(key, MISSING)
        desired = approved.get(key, MISSING)
        actual = destination.get(key, MISSING)
        if _same(before, desired) or _same(actual, desired):
            continue
        if not _same(actual, before):
            conflicts.append({
                "field": key, "baseline": _display(before),
                "destination": _display(actual), "approved": _display(desired),
            })
            continue
        changes.append({"field": key, "from": _display(actual), "to": _display(desired)})
        if desired is MISSING:
            candidate.pop(key, None)
        else:
            candidate[key] = desired

    if conflicts:
        return {"status": "CONFLICT_REVIEW_REQUIRED", "changes": [],
                "conflicts": conflicts, "candidate": None}
    return {"status": "PROPOSAL_READY" if changes else "NO_CHANGE_REQUIRED",
            "changes": changes, "conflicts": [], "candidate": candidate}


def verify_observed(proposal, observed):
    """Compare the supplied observed record with the proposed configuration.

    Saving the configuration and authorizing the change are separate operations.
    """
    if proposal.get("status") not in ("PROPOSAL_READY", "NO_CHANGE_REQUIRED"):
        return {"status": "NOT_VERIFIABLE", "mismatched_fields": []}
    expected = proposal.get("candidate")
    if not _valid(expected) or not _valid(observed):
        return {"status": "INVALID_INPUT", "mismatched_fields": []}
    mismatches = [
        key for key in sorted(expected.keys() | observed.keys())
        if not _same(expected.get(key, MISSING), observed.get(key, MISSING))
    ]
    return {"status": "READBACK_MISMATCH" if mismatches else "READBACK_MATCH",
            "mismatched_fields": mismatches}


def run_fixture(path):
    fixture = json.loads(Path(path).read_text(encoding="utf-8"))
    proposal = reconcile(fixture["baseline"], fixture["destination"], fixture["approved"])
    return {"proposal": proposal,
            "verification": verify_observed(proposal, fixture["observed"])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", help="Path to the JSON configuration versions")
    args = parser.parse_args()
    print(json.dumps(run_fixture(args.fixture), indent=2))
