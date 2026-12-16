# Evidence and methodology | How results were established

The project has two complementary forms of evidence: dated records from actual operations and three executable Python models that demonstrate specific rules with synthetic data.

## Evidence register

| Source and date | Recorded result | Measurement scope |
|---|---|---|
| December 14 workspace inventory | 15 packages × six core documents = 90 documents | Includes packages at different stages. |
| October 13 calendar export and processing record | 334 unique events: 296 assignment-type, 38 course-calendar-type; 308 date-only, 26 literal timestamps | One dated source export across eight courses. |
| October 21 calendar verification register | 292 active events: 288 timed, four date markers; zero unintended overlaps between executable timed commitments | Audit through November 22, after reconciliation. |
| November 4 recovery and release records | 21,208-line archive recovered; three saved governing files matched the approved versions | Recovery and release checkpoint; a subsequent context-selection failure was diagnosed. |
| December 13 recovery and activation records | 24,567-line archive; accepted seven-check dry run | Specific recovery and handoff checks. |
| December 13 change and dependency review | 12 governing records updated across four owners; 871,101 prior bytes retained; 184 events reviewed, including 26 relevant entries | The approved change and the reviewed calendar window. No calendar edits were required. |
| A01, B01 and C01 models and tests | Reproducible decisions, validation and failure handling | Synthetic inputs and local reference models. |

The operational results come from internal inventories, audits and verification receipts. Selected excerpts are published below and in the case studies; original records remain private.

[Read the operational case studies](OPERATIONAL_CASE_STUDIES.md).

## Selected real records

**December 13 change-management case.** [Follow the real evidence](REAL_CHANGE_EVIDENCE.md) from the approved decision through current state, work requirements, operating rules and the verification receipt.

**November 4 context-selection correction.** The assistant resumed another project after being asked to return to work before a protocol discussion. The corrective record states:

> A bare “continue where we left off” must use the user's *immediate conversational referent*, not blindly select the newest line of the historical source.

This rule means identifying which point the user is referring to in the conversation rather than automatically choosing the latest historical entry. The quoted sentence is preserved from the original record.

**Handoff template.** The framework records the following fields when transferring work:

```text
Source conversation and capture date
Last relevant user message + complete available assistant reply
Outstanding request and the next authorized action
Latest material corrections and negative constraints
Current owner/source map and relevant evidence links
Capture boundary: SEALED or UNSEALED, with limitations
```

The capture boundary indicates whether the available source and stopping point have been established or whether uncertainty remains.

## Reproducible technical evidence

| Evidence | What it checks |
|---|---|
| [A01 tests](../demos/a01/tests/test_a01.py) | Source conflicts, scheduling capacity, approval, in-memory write verification and simulated failures. |
| [B01 wording cases](../demos/b01/fixtures/b01_synthetic_cases.json) | Expected context-selection and action-scope decisions for specific requests. |
| [C01 tests](../demos/c01/tests/test_c01.py) | Applying approved changes, retaining local changes, blocking conflicts and detecting mismatches in supplied read-back data. |
| [CI workflow](../.github/workflows/tests.yml) | Compilation, tests, four JSON snapshots and execution of all three models on Python 3.10 and 3.12. |

Run the models using the [README instructions](../README.md). The automated results establish behavior under the included conditions. The operational case studies provide the separate evidence of real-world application.

## Scope of the evidence

The historical metrics describe the recorded operational checks and scale of the framework. Test results describe the synthetic models. The original private transcripts, calendars and populated project records are kept outside the repository. The source excerpts and dated measurements allow readers to understand how the operational findings were established.

[Architecture](ARCHITECTURE.md) · [Project README](../README.md)
