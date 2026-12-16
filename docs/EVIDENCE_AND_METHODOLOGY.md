# Evidence and methodology | How results were established

The project combines dated records from actual operations with executable reference models using synthetic data. This register identifies the basis and scope of the major results. The original populated operating records remain private.

## Operational evidence register

| Source and date | Recorded result | Scope |
|---|---|---|
| December 14 workspace inventory | 15 packages × six core documents = 90 documents; seven domain categories | Includes different lifecycle stages, excludes supplementary records and archived duplicates. |
| Fall 2026 demand records | Eight course demand interfaces | Separate count from workspace inventory. |
| October 12 learning transfer-kit record | Python and SQL reference dossiers, start guide, master playbook and controlled adoption method | Design and transfer materials; learning progress tracked separately. |
| October 13 Canvas export and normalization record | 334 unique entries: 296 assignment-type, 38 course-calendar-type; 308 date-only, 26 literal timestamps | Dated export across eight courses; stable identifiers, UTC conversion and SHA-256 snapshot check. |
| October 21 calendar verification register | 292 active events: 288 timed, four date markers; zero unintended executable timed overlaps | Five query windows through November 22, after reconciliation. |
| November 4 archive recovery record | 21,208 lines, 1,180,433 bytes, 336 timestamped records, 122 user turns | Archive reconstruction and SHA-256 byte-preservation checks. |
| November 4 UCP v3.2 R1 deployment receipt | 3/3 governing files read-back matched; three rollback copies preserved; independent two-turn test passed | Specific controlled release; canonical paths retained. |
| November program-design record | 23 discussion parts, 44 evaluated initiatives | Program scope, priorities and conditional sequencing. |
| November 12 document release | Three approved DOCX/PDF pairs, six promoted files | Text equivalence, page rendering, links, editable content and version preservation. |
| November 19 reliability review | Four academic workspace reports reviewed | Observed recurring operating failures. |
| November 24 retrospective | Six tasks: two strong, one mixed, three material first-pass failures | Bounded process-improvement assessment. |
| December 6 configuration correction | Dropped local exception reconciled; three-way preservation method formalized | Actual cross-platform change incident and resulting governance rule. |
| December 13 archive recovery and activation | 24,567 lines, 1,152,567 bytes; nine updated records matched; 3,095,732 prior bytes retained; six archived sources matched; seven-check dry run passed | Specific recovery, source and activation verification. |
| December 13 cross-owner change and dependency review | 12 updated records across four owners; 871,101 prior bytes retained; 184 calendar events reviewed, 26 relevant entries, zero affected stale requirements | Approved change and reviewed calendar window; no calendar edit required. |

[Read the cases](OPERATIONAL_CASE_STUDIES.md) for problem, method, outcome and significance. [Inspect representative operating records](OPERATING_RECORDS.md) to see how the controls are documented and used.

## Selected original records

**December 13 change management.** [Follow the actual evidence](REAL_CHANGE_EVIDENCE.md) from the approved decision through current state, demand, operating rules and verification.

**November 4 context selection.** The corrective record states:

> A bare “continue where we left off” must use the user's *immediate conversational referent*, not blindly select the newest line of the historical source.

The rule requires selecting the point the user actually means rather than the most recent entry in an archive.

**November 4 controlled release.** The Global UCP v3.2 R1 deployment receipt records:

> All three production uploads succeeded; readback source files byte-match the staged deployment and verified SHA-256 values.

It also documents rollback copies, stable file paths and a successful independent two-turn continuation test.

**Handoff template.** The framework records:

```text
Source conversation and capture date
Last relevant user message + complete available assistant reply
Outstanding request and the next authorized action
Latest material corrections and negative constraints
Current owner/source map and relevant evidence links
Capture boundary: SEALED or UNSEALED, with limitations
```

The capture boundary indicates whether the available source and stopping point have been established or whether uncertainty remains.

## Verification methods

| Method | What it checks |
|---|---|
| Stable identifiers and source fingerprints | Duplicate entries, changed source snapshots, original record integrity. |
| SHA-256 and direct read-back | Whether saved content matches the expected file; whether prior content was preserved. |
| Calendar coverage and overlap checks | Whether the relevant date windows were covered and timed commitments conflict. |
| Owner and version comparison | Whether a requirement is current, approved and assigned to the correct owner. |
| Dry run and activation checks | Whether a replacement can retrieve applicable context and proceed from the correct checkpoint. |
| Content and visual review | Whether final deliverables satisfy actual requirements and are usable in their intended format. |
| Regression and snapshot tests | Whether executable reference models return expected decisions and outputs after changes. |

## Public technical evidence

| Evidence | What it checks |
|---|---|
| [A01 tests](../demos/a01/tests/test_a01.py) | Source conflicts, scheduling capacity, input validation, approval, write verification and failure handling. |
| [B01 cases](../demos/b01/fixtures/b01_synthetic_cases.json) | Expected context selection and action scope for specified requests. |
| [C01 tests](../demos/c01/tests/test_c01.py) | Applying approved changes, preserving local changes, blocking conflicts and detecting read-back mismatches. |
| [CI workflow](../.github/workflows/tests.yml) | Compilation, test suites, saved JSON output checks and execution on Python 3.10 and 3.12. |
| [Repository release history](https://github.com/ubongbuzzz-dev/operations-knowledge-management-framework/commits/main/) | Versioned changes and preservation of earlier revisions. |

Historical repository review covered 45 reachable file versions across seven main commits and a development branch, with a review of workflow logs. The subsequent hardening restricted CI permissions, disabled checkout credential persistence and excluded private working files. That review describes the November checkpoint.

Operational measurements are dated internal records of work and verification. Test results establish the behavior of the synthetic models under included conditions. Original private documents and conversations remain outside the repository. [Run the examples](../README.md) · [Architecture](ARCHITECTURE.md)
