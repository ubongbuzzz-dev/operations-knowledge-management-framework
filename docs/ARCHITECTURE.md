# Architecture | How the projects and tools work together

The framework organizes work into independently managed projects, or workstreams. Each has an owner, current records and rules. A shared system for coordinating changes connects them while keeping responsibility for each decision clear.

## Operating architecture

| Layer | Responsibility | Example |
|---|---|---|
| Project owners | Maintain the current requirements, decisions and task status | A course workspace records a changed assignment deadline. |
| Information governance | Check which source and version to trust; preserve decision history | Compare an instructor's updated requirement with an older calendar entry. |
| Coordination and decision support | Identify affected projects, dependencies, priorities and alternatives | Decide whether a deadline change requires moving planned work. |
| Scheduling and execution | Check available time and carry out approved changes | Reserve work time around existing commitments. |
| Verification and recovery | Read back the result, catch errors and record where to resume | Compare a saved record against the approved change. |

```mermaid
flowchart TD
    U["Human decision owner"] --> G["Shared rules: source authority, change control, verification"]
    G --> A["Academic and career workspaces"]
    G --> T["Technical-learning workspaces"]
    G --> L["Leadership and project workspaces"]
    A --> R["Project records: current state, rules, history"]
    T --> R
    L --> R
    R --> D["Work requirements and approved handoffs"]
    D --> S["Scheduling workspace: capacity and timing"]
    S --> C["Google Calendar and execution tools"]
    C --> V["Read-back and evidence"]
    V --> R
    X["Canvas exports and original sources"] --> R
```

The scheduling workspace decides when work fits, while each project owner determines what the work requires and whether it is complete. I approve consequential commitments and external changes.

## Tools and their roles

| Tool or record | Role |
|---|---|
| ChatGPT | Project workspaces, source review, coordination and verification. |
| Claude | Delegated research, configuration updates and artifact preparation using versioned requirements. |
| Markdown and text documents | Requirements, current state, rules, decisions, source indexes and handoffs. |
| Canvas exports | Course requirements and calendar entries at a known date. |
| Google Calendar | Scheduling destination for approved changes and subsequent read-back. |
| Python and GitHub | Executable reference models, test data, version control and automated testing. |

I coordinate these tools through structured records, native capabilities and explicit handoffs.

## Information architecture

Information is organized by how it is used.

| Retrieval tier | Content | Purpose |
|---|---|---|
| HOT — current state | Active work, current decisions, open questions and the next action | Resume work accurately. |
| WARM — decision history | Previous decisions, corrections, evidence indexes and replaced versions | Understand what changed and why. |
| COLD — original evidence | Source documents, exports and archived conversations | Resolve disputes, check sources and recover missing context. |

Each standardized workspace has six core documents:

| Document | What it holds |
|---|---|
| Current State | Active requirements, status and next steps. |
| Master Memory | Durable knowledge and detailed history. |
| Decision & Source Index | Decision history, source references and corrections. |
| Operating Rules | Requirements for how the workspace operates. |
| Successor Chat Bootstrap Prompt | Instructions for initializing a replacement conversation. |
| Migration Manifest | Source inventory, exact handoff point and recovery checks. |

Original sources are stored separately. The system retrieves relevant records when needed rather than loading the entire history into every task.

## Integration interfaces and change control

A demand record tells the scheduling workspace who owns the work, what is required, its deadline, estimated effort, dependencies, readiness and status. The scheduling workspace checks the current requirements against actual capacity before proposing or making an approved change.

Changes across projects require special care: a new central update may be based on an earlier version and could overwrite valid decisions made locally. I designed a three-way reconciliation process that compares:

1. The last accepted version (baseline).
2. The actual version in use (destination).
3. The approved changes.

The process applies the intended changes, preserves unrelated decisions and flags conflicts for review. The updated record is read back and compared against the expected result. Connected systems are changed only where the impact review shows it is needed.

[Follow the real change](REAL_CHANGE_EVIDENCE.md) · [Try the C01 reconciliation model](C01_CONFIGURATION_RECONCILIATION.md)

## Continuity and recovery

A handoff records where the substantive work stopped, what remains open, what action is authorized, the relevant constraints and which sources support the next step. Recovery checks which actions were completed, which remain open and which are uncertain, so completed work is not blindly repeated.

The [B01 incident](B01_FAILURE_AND_RECOVERY.md) revealed that preserving records alone was insufficient: the assistant had the information but resumed the wrong task. I corrected how historical requests are interpreted and how the scope of the next action is determined. The [operational case studies](OPERATIONAL_CASE_STUDIES.md) cover later recovery and activation checks.

## Status and verification

The system tracks proposed, authorized, scheduled, completed and verified work as distinct states. For example, saving a calendar block confirms that time was scheduled; confirming the task itself requires separate evidence.

Three synthetic Python models demonstrate the key controls:

- [A01](A01_WORKFLOW.md): deadline validation, scheduling, approval and in-memory read-back.
- [B01](B01_FAILURE_AND_RECOVERY.md): selecting the correct historical checkpoint and checking the authorized action.
- [C01](C01_CONFIGURATION_RECONCILIATION.md): preserving local decisions when applying an approved configuration change and comparing the supplied read-back.

[Operational cases](OPERATIONAL_CASE_STUDIES.md) · [Evidence and methodology](EVIDENCE_AND_METHODOLOGY.md) · [Project README](../README.md)
