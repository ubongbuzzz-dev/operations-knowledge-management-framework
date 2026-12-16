# Architecture | How the management system works

I designed a decentralized operating environment: shared rules and a central coordination layer connect specialized AI-assisted workspaces, while each workspace maintains responsibility for its own requirements and evidence. A workspace owner is the designated part of the system responsible for an area of work; I retain final decision and approval authority.

## System structure

```mermaid
flowchart TD
    U["Human decision owner"] --> G["Shared rules: authority, research, QA, recovery"]
    G --> S["Central strategy and program coordination"]
    G --> O["Specialized operating workspaces"]
    S <-->|"Priorities and requirements"| O
    X["Canvas, work records, original sources"] --> O
    R["External research and evidence"] --> S
    O --> D["Current records, decision history and source index"]
    D --> I["Demand records and handoffs"]
    S --> I
    I --> C["Scheduling: capacity, dependencies, timing"]
    I --> A["Delegated research and deliverable work"]
    C --> T["Google Calendar and native task tools"]
    A --> P["ChatGPT, Claude and appropriate external tools"]
    T --> V["Verify results and record status"]
    P --> V
    V --> D
    V --> G
```

## Responsibility and scale

The December 14 inventory recorded 15 distinct standardized packages (90 core documents). The seven domain categories below include packages at different stages.

| Domain | Packages | Responsibilities |
|---|---:|---|
| Academic operations | 7 | Course requirements, source materials, deadlines, task status and course-specific support. |
| Technical learning | 3 | Python, SQL and Excel instruction, feedback and independent skill evidence. |
| Career and program strategy | 1 | Research, professional-development roadmap, career decisions and cross-domain priorities. |
| Scheduling and execution | 1 | Calendar capacity, timing, duration, conflicts and placement. |
| Organizational leadership | 1 | Organization-specific projects and coordination. |
| Business research | 1 | Research scope, sources, analysis and deliverables. |
| Personal and travel logistics | 1 | Cost, travel constraints, dependencies and plans. |

Eight separate course-owned demand records feed the scheduling layer; that count is distinct from the workspace inventory. A course-support workspace does not replace the authoritative course owner.

## Information architecture

The framework organizes information by when it is needed, so the current work remains easy to retrieve while older evidence stays available.

| Layer | Content | Purpose |
|---|---|---|
| HOT — current state | Active requirements, priorities, current decisions, open questions and next action | Resume work accurately. |
| WARM — decision history | Detailed reasoning, earlier versions, corrections, exceptions and indexed evidence | Understand what changed and why. |
| COLD — original evidence | Original documents, exports, artifacts, code and archived conversations | Resolve disputes, reconstruct history and verify sources. |

Each standardized workspace has six core documents:

| Document | Function |
|---|---|
| Current State | Active objectives, status, priorities, exact stopping point and next action. |
| Master Memory | Durable knowledge, requirements, facts, preferences, reasoning, rejected alternatives, corrections and results. |
| Decision & Source Index | Sources, decision provenance, version changes, superseded requirements and evidence references. |
| Operating Rules | Workspace authority, constraints, decision methods and acceptance criteria. |
| Successor Chat Bootstrap Prompt | Instructions for initializing and testing a replacement conversation. |
| Migration Manifest | Source inventory, handoff requirements, completeness and verification checks. |

The system retains older records as history, distinguishes active and unresolved decisions, and uses the source appropriate to the task. Historical reconstruction may require an original archived record; current work requires the latest applicable authority. This preserves data lineage, or the ability to trace information back to its source.

## Integration interfaces

A demand record conveys who owns the work, its requirements, deadline, effort, dependencies, priority, readiness and status. The scheduling workspace checks these against available time and existing commitments. Project owners determine what work requires and whether it is complete.

A cross-platform context package instead carries relevant requirements, source evidence, operating criteria and decision history to a delegated tool. Independent discovery, evaluation and implementation can occur in different environments while sharing the same applicable standards. The receiving tool's actual configuration is checked before replacement.

## Tools and their roles

| Tool or record | Role |
|---|---|
| ChatGPT | Specialized workspaces, source review, research, coordination and verification. |
| Claude | Delegated research, opportunity screening, document preparation and configuration updates. |
| Markdown and text records | Current requirements, durable knowledge, decision history, rules and handoffs. |
| Canvas calendar exports | Dated academic requirements and source calendar records. |
| Google Calendar and native task tools | Approved scheduling, reminders, monitoring and read-back. |
| Excel, Word, PowerPoint and other selected tools | Produce and inspect deliverables in the environments suited to their actual use. |
| GitHub and Python | Versioned public reference models, test inputs, reproducible results and automated checks. |

I connect these tools through shared records, clear responsibilities and defined procedures for transferring work. [See representative operating artifacts](OPERATING_ARTIFACTS.md).

## Change control

A central update can affect several workspaces, but replacing a current configuration with an older revised copy can erase valid local changes. I designed a three-way reconciliation process:

1. Identify the last accepted version.
2. Inspect the actual version in use, including local decisions.
3. Compare the approved changes with both versions.

The process applies the intended change, preserves unrelated decisions, flags disagreements and verifies the saved result against the expected state. Connected systems are changed only when the impact review identifies a need.

[Actual change evidence](REAL_CHANGE_EVIDENCE.md) · [C01 executable model](C01_CONFIGURATION_RECONCILIATION.md)

## Continuity and controlled releases

The Universal Continuity Protocol, Playbook and Launcher Reference define how to establish, synchronize, recover and migrate workspaces. A handoff captures the exact point where work stopped, the outstanding request, constraints, available evidence and next authorized action.

```mermaid
flowchart LR
    A["Recover original records"] --> B["Check current authority and stopping point"]
    B --> C["Preserve history and rollback copies"]
    C --> D["Prepare updated records"]
    D --> E["Compare saved files with approved versions"]
    E --> F["Test replacement conversation"]
    F --> G{"Acceptance checks pass?"}
    G -->|Yes| H["Approve activation"]
    G -->|No| J["Repair specific failure"]
    J --> D
```

When an interrupted operation has uncertain status, the system first checks what actually occurred and resumes verified unfinished work. A recovered conversation may still misinterpret a request; the B01 incident led to a separate control for selecting the right historical point and action scope.

## Verification and improvement

The framework keeps proposed, approved, scheduled, started, completed, verified and independently mastered states distinct. Each type of work has appropriate acceptance checks, such as source completeness, calculation accuracy, file integrity, interactive behavior or visual legibility.

Actual failures feed back into operating rules. The November quality review and subsequent correction of the cross-platform configuration process are examples. [Operating capabilities](OPERATING_CAPABILITIES.md) · [Operational cases](OPERATIONAL_CASE_STUDIES.md)

Three Python reference models demonstrate deadline coordination ([A01](A01_WORKFLOW.md)), context selection ([B01](B01_FAILURE_AND_RECOVERY.md)) and configuration reconciliation ([C01](C01_CONFIGURATION_RECONCILIATION.md)). [Evidence and methodology](EVIDENCE_AND_METHODOLOGY.md) · [README](../README.md)
