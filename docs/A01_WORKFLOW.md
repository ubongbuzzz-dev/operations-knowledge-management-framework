# A01 | Coordinating a deadline change

**Synthetic example.** A project owner confirms that a deadline has moved from **November 20 to November 18, 2026**. Two hours of work need to fit around three existing commitments. The model searches **9 a.m.–6 p.m. on November 18**; it uses a single-day planning window rather than a specific due hour.

## Decision sequence

| Step | What is checked or produced |
|---|---|
| 1. Establish the requirement | Find the latest verified owner update. Stop if a newer update is unverified or if two records at the same latest revision disagree. |
| 2. Check available time | Find available minutes around existing commitments, without moving them. |
| 3. Propose | Propose 11 a.m.–noon and noon–1 p.m. using the sample input (fixture). |
| 4. Await authorization | Require both approval and an explicit instruction to save the proposed change. |
| 5. Write and read back | Save to a separate calendar held in memory, then read it back and compare all blocks with the expected result. |
| 6. Report actual state | Report a failed write or a mismatch accurately; keep the project task status **NOT_COMPLETED**. |

The model checks for a new commitment added after planning but before saving. This catches conflicts that arise after a schedule is proposed.

## Outcomes implemented by the model

| Status | Meaning |
|---|---|
| `INVALID_INPUT` | Malformed source, calendar block, day, or time requirement |
| `BLOCKED_UNVERIFIED_SOURCE` | No verified owner source |
| `BLOCKED_NEWER_UNVERIFIED` | A newer owner revision needs verification |
| `BLOCKED_CONFLICTING_OWNER_REVISION` | Equal latest owner revisions disagree about the deadline |
| `INSUFFICIENT_CAPACITY` | Work does not fit in the specified deadline-day window |
| `AWAITING_AUTHORIZATION` | Time proposed; change not approved |
| `AUTHORIZED_PROPOSAL_ONLY` | Approved proposal, but no commit requested |
| `BLOCKED_CONFLICT` | A new commitment conflicts with a previously prepared proposal |
| `WRITE_FAILED_NO_COMMIT` | Injected simulated write failure |
| `WRITE_VERIFICATION_FAILED` | Injected read-back corruption detected and rolled back |
| `SYNTHETIC_COMMIT_VERIFIED` | Exact **in-memory** read-back matched; task still not completed |

The model calculates `existing_preserved` by comparing the original blocks with the resulting calendar. It reports `SYNTHETIC_COMMIT_VERIFIED` only when the in-memory calendar matches the expected result. If a simulated write produces a mismatch, the model restores the previous state. Actual calendar changes are handled separately through the operating framework.

## Reproduce

From the repository root:

```bash
python -m unittest discover -s demos/a01/tests -v
python demos/a01/src/a01_simulation.py demos/a01/fixtures/a01_fictional_scenario.json --authorized --commit
python demos/a01/src/a01_simulation.py demos/a01/fixtures/a01_fictional_scenario.json --authorized --commit --write-fail
python demos/a01/src/a01_simulation.py demos/a01/fixtures/a01_fictional_scenario.json --authorized --commit --readback-fail
```

The fixture's `needed_minutes` controls the requested duration. Calendar blocks require an explicit date and clock time (YYYY-MM-DDTHH:MM or a space instead of T), without timezone offsets. Zero seconds are accepted; nonzero seconds or fractions are rejected instead of rounded. Date-only records belong in the deadline register, not the timed calendar. Source verification must be a Boolean (`true` or `false`).

[Visual walkthrough](VISUAL_WALKTHROUGH.md) · [Architecture](ARCHITECTURE.md) · [Evidence and methodology](EVIDENCE_AND_METHODOLOGY.md)
