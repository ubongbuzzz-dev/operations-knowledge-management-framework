# Operations & Knowledge Management Framework

Independent, AI-assisted business systems design and implementation | September 2026–present

I designed and operate a system that keeps coursework, career development, leadership and independent projects coordinated as requirements and priorities change. It connects project records, decisions, schedules and execution checks across separate tools.

**The problem:** When a deadline or requirement changed in one place, another project or calendar could still rely on the old information. Important decisions were sometimes lost, and a scheduled task could be mistaken for completed work.

**My solution:** Establish which source controls each requirement, keep current decisions and their history organized, identify the work affected by a change, and verify that approved changes actually take effect.

## Results from real use

| Area | Documented result |
|---|---|
| Information architecture | Standardized 15 project workspace packages with 90 core documents for tracking decisions, managing work and recovering context. |
| Data integration | Converted 334 unique course-calendar entries across eight courses into a structured, validated register. |
| Resource coordination | Audited 292 calendar events and resolved scheduling conflicts to zero unintended overlaps at the October 21 verification checkpoint. |
| Incident recovery | Restored 21,208- and 24,567-line archives; the December 13 replacement workspace passed a seven-check dry run before activation. |
| Change management | Updated and verified 12 governing records across four workspaces, preserving prior records; reviewed 184 calendar events and found no further edits were needed for that change. |

The workspace count is from the December 14 inventory and includes projects at different stages. [See how these results were achieved](docs/OPERATIONAL_CASE_STUDIES.md) · [Follow an actual change through the source records](docs/REAL_CHANGE_EVIDENCE.md).

## How the system works

```mermaid
flowchart TD
    A["Requirement changes"] --> B["Check the source and current version"]
    B --> C["Update current records and preserve history"]
    C --> D["Identify affected projects and scheduling needs"]
    D --> E{"Action approved?"}
    E -->|No| F["Return a proposal"]
    E -->|Yes| G["Carry out the approved change"]
    G --> H["Read back and verify the result"]
    H --> C
```

Each project has a designated owner responsible for its requirements and progress. Shared rules and handoffs connect those projects with the scheduling system. I use ChatGPT, Claude, structured text records, Canvas exports and Google Calendar to operate the framework.

[Explore the system architecture](docs/ARCHITECTURE.md).

## My role

I identified the problems, defined requirements and success criteria, designed the information structure and workflows, directed AI-assisted implementation, tested results and corrected failures. I manage the system's ongoing operation and decide which changes to approve.

## Explore the project

| Case | What it demonstrates |
|---|---|
| [Real operational cases](docs/OPERATIONAL_CASE_STUDIES.md) | How I integrated data, coordinated schedules, recovered interrupted work and managed changes across projects. |
| [A01: Deadline coordination](docs/A01_WORKFLOW.md) | Check a changed deadline, find available time, require approval and verify a simulated calendar update. |
| [B01: Context selection and recovery](docs/B01_FAILURE_AND_RECOVERY.md) | Select the right point in conversation history and respect the scope of an authorized action. |
| [C01: Configuration reconciliation](docs/C01_CONFIGURATION_RECONCILIATION.md) | Apply an approved update while preserving valid local decisions; identify conflicts and verify supplied results. |
| [Visual walkthrough](docs/VISUAL_WALKTHROUGH.md) | Follow the deadline example without running code. |
| [Evidence and methodology](docs/EVIDENCE_AND_METHODOLOGY.md) | Understand how operational results were measured and how the examples are tested. |

### Run the executable examples

Python **3.10+**, standard library only. No API keys, private records or live calendar access required.

```bash
python -m unittest discover -s demos/a01/tests -v
python -m unittest discover -s demos/b01/tests -v
python -m unittest discover -s demos/c01/tests -v

python demos/a01/src/a01_simulation.py demos/a01/fixtures/a01_fictional_scenario.json --authorized --commit
python demos/b01/src/b01_reference_model.py demos/b01/fixtures/b01_synthetic_cases.json
python demos/c01/src/c01_reconcile.py demos/c01/fixtures/c01_synthetic_case.json
```

[![Python tests](https://github.com/ubongbuzzz-dev/operations-knowledge-management-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/ubongbuzzz-dev/operations-knowledge-management-framework/actions/workflows/tests.yml)

GitHub Actions checks compilation, unit and regression tests, four saved output snapshots and all three example commands on Python 3.10 and 3.12.

## Project scope

The operating framework runs across the tools and records described above. The three Python examples are AI-assisted reference models that use synthetic data to make specific design rules reproducible. The case studies report results from real use, with selected source excerpts and measurement details in the [evidence register](docs/EVIDENCE_AND_METHODOLOGY.md). Original private records are kept outside the public repository.
