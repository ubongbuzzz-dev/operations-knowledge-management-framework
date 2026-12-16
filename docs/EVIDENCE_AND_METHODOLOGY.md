# Evidence, methodology, and privacy-safe operational excerpts

This project combines real operating records with three fictional Python models. Keeping these evidence types separate is central to its design.

## Evidence register

| Evidence | Recorded result | Boundary |
|---|---|---|
| December 14 workspace inventory | 15 standardized packages; six core continuity documents each (90 total) | Documented minimum footprint, including different lifecycle stages; not 15 simultaneously active production deployments |
| October 13 calendar export and normalization record | 334 unique events: 296 assignment-type, 38 course-calendar-type; 308 date-only, 26 literal timestamps | Dated source snapshot across eight courses; not an assignment-completion count |
| October 21 calendar verification register | 292 active events, including 288 timed and four local-date/all-day markers; zero unintended executable timed overlaps | Bounded audit through November 22 after reconciliation; not a permanent guarantee or completed-work measure |
| November 4 recovery and release records | 21,208-line archive recovered; three installed governing files read back and matched | Historical recorded operational evidence; wrong context selection was subsequently diagnosed |
| December 13 recovery and activation records | 24,567-line archive; accepted independent seven-check dry run | Dated recovery and handoff verification, not general reliability testing |
| December 13 cross-owner change and downstream review | 12 governing records updated across four owners; 184 calendar events reviewed, including 26 relevant entries; zero affected stale requirements found | Scoped dependency assessment; no calendar edits required in that reviewed window |
| Public A01, B01 and C01 fixtures and tests | Reproducible rule behavior and injected failure cases | Synthetic inputs and local state; not live calendar, production integration or productivity evidence |

The first six rows summarize internal inventory, audit, release and recovery records. They are historical documented findings, not independent third-party certification. The original records remain private because they include personal and operational material. No private data is necessary to reproduce the public models.

[Operational case studies](OPERATIONAL_CASE_STUDIES.md) explain the decisions and methods behind these counts.

## Small excerpts from real records

**Coherent real evidence chain.** [December 13 change-management evidence](REAL_CHANGE_EVIDENCE.md) provides short source-grounded excerpts from current state, demand, operating rules, the governing change-preservation rule and the verification receipt. It traces one authorized change rather than relying on a historical test-count quotation.

**WARM — the November 4 correction.** The recorded behavior was to select another workstream after a request to return to work before a protocol discussion. The corrective decision states:

> A bare “continue where we left off” must use the user's *immediate conversational referent*, not blindly select the newest line of the historical source.

The behavioral description is a privacy-safe summary; the quoted corrective sentence is from the dated source.

**Handoff — field structure from the governing protocol.** A source-fidelity handoff carries:

```text
Source conversation and capture date
Last relevant user message + complete available assistant reply
Outstanding request and the next authorized action
Latest material corrections and negative constraints
Current owner/source map and relevant evidence links
Capture boundary: SEALED or UNSEALED, with limitations
```

This outlines the actual handoff fields without exposing populated private records.

## Reproducible technical evidence

| Evidence | What can be verified |
|---|---|
| [A01 tests](../demos/a01/tests/test_a01.py) | Source conflict, scheduling capacity, approval, in-memory read-back and injected faults |
| [B01 wording cases](../demos/b01/fixtures/b01_synthetic_cases.json) | Bounded context selection and action scope against specified expected decisions |
| [C01 tests](../demos/c01/tests/test_c01.py) | Three-way delta, conflict blocking, preservation and supplied read-back comparison |
| [CI workflow](../.github/workflows/tests.yml) | Compilation, tests, four JSON snapshots and example execution on Python 3.10 and 3.12 |

Run the examples using the [README instructions](../README.md). A passing test establishes behavior under the included conditions only; it does not establish reliability of a language model or an external integration.

## Ownership and limits

I own the problem definition, requirements, architecture and workflow decisions, implementation direction, acceptance criteria, testing requirements, defect identification, corrective feedback and ongoing operation. Implementation and operational analysis use AI assistance. The public cases do not establish independently authored software or full enterprise deployment.

No claim is made about measured ROI, customer adoption, time savings, enterprise scale or causality. Historical counts are retained with their dates and denominators. Private transcripts, calendars, personal identifiers, credentials and populated operational records are not included in these case studies.

[Architecture](ARCHITECTURE.md) · [Project README](../README.md)
