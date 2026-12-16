# Architecture | Connecting independently owned workstreams

The framework is an AI-assisted operating environment for coordinating projects, information and execution across separate tools. It combines a shared governance model with domain-specific requirements and explicit human authority. Its purpose is reliable coordination, not centralizing every record or automating every decision.

## Operating architecture

| Layer | Responsibility | Example |
|---|---|---|
| Domain owners | Maintain authoritative requirements, decisions and task status | A course owner establishes the current deadline |
| Source and information governance | Resolve revision, provenance and authority; retain history | Compare a current instruction with an older calendar entry |
| Coordination and decision support | Identify dependencies, affected owners, alternatives and priorities | Determine whether a changed deadline requires scheduling |
| Scheduling and execution | Check capacity and perform specifically authorized changes | Reserve time around existing commitments |
| Verification and recovery | Read back the actual result, detect defects, preserve the continuation point | Compare the installed record with the approved change |

```mermaid
flowchart TD
    U["Human decision owner"] --> G["Shared governance: authority, change control, QA"]
    G --> A["Academic and career owners"]
    G --> T["Technical-learning owners"]
    G --> L["Leadership and project owners"]
    A --> R["Owner records: current state, rules, history"]
    T --> R
    L --> R
    R --> D["Demand interfaces and authorized handoffs"]
    D --> S["Scheduling owner: capacity and placement"]
    S --> C["Google Calendar / native execution tools"]
    C --> V["Read-back and operational evidence"]
    V --> R
    X["Canvas exports and original source records"] --> R
```

The scheduling owner controls placement and resource constraints, not the substantive requirements or completion status of another domain. The user retains authority over consequential commitments and external actions.

## Actual operating environments

| Environment | Role |
|---|---|
| ChatGPT | AI-assisted domain workspaces, source review, coordination and verification |
| Claude | Delegated research/configuration and artifact work under versioned requirements |
| Structured Markdown and text records | Requirements, current state, rules, decisions, source indexes and handoffs |
| Canvas exports | Dated course requirements and source calendar records |
| Google Calendar | Scheduling destination; timing and read-back remain separate from task completion |
| Python and GitHub | Small reproducible reference models, fixtures, version control and continuous integration |

These are human-coordinated environments, not a claim of custom APIs or autonomous production integration.

## Information architecture

| Retrieval tier | Content | Purpose |
|---|---|---|
| HOT — current state | Active work, latest decisions, unresolved questions, exact next action | Accurate everyday continuation |
| WARM — history and rationale | Decision changes, corrections, indexed evidence, superseded versions | Explain why a current instruction is authoritative |
| COLD — original evidence | Original records, exports, archived conversations and supporting documents | Resolve disputes, verify provenance and recover context |

Each standardized workspace package contains six complementary records: current state, master memory, decision and source index, operating rules, successor bootstrap instructions, and a migration manifest. Additional source material is maintained separately. Preservation and retrieval are distinct: retaining information does not mean loading every historical record into every task.

## Integration interfaces and change control

Standardized demand records convey the owner, requirement, deadline, estimated effort, dependencies, readiness and status to the scheduling layer. The receiving owner evaluates actual constraints rather than treating a historical plan as an instruction to execute.

A later revision can conflict with valid changes already made locally. For interconnected configurations, the reconciliation method considers three inputs:

1. The last accepted authoritative baseline.
2. The actual current destination, including valid local decisions.
3. Approved pending changes.

Only affected scope is revised; valid unrelated decisions remain intact. The resulting destination is read back and checked, and downstream records are changed only where impact is established.

[Real evidence chain](REAL_CHANGE_EVIDENCE.md) · [C01 reconciliation example](C01_CONFIGURATION_RECONCILIATION.md)

## Continuity and recovery

A handoff identifies the exact substantive stopping point, outstanding request, next authorized action, applicable constraints and evidence boundary. Recovery separates historical reconstruction from current work and distinguishes completed, incomplete and unknown actions to prevent blind repetition.

The [B01 incident](B01_FAILURE_AND_RECOVERY.md) demonstrates why preserved context alone is insufficient: records existed, but the wrong work was selected. The correction strengthened referent selection and action authority. The [real operational cases](OPERATIONAL_CASE_STUDIES.md) describe subsequent controlled recovery and activation checkpoints.

## Status integrity and bounded demonstrations

Proposed, authorized, scheduled, completed and verified are separate states. A calendar write does not establish task completion. A polished output does not establish that its underlying requirements have been met.

The fictional [A01 model](A01_WORKFLOW.md) resolves a changed deadline, proposes time around protected commitments, waits for authorization, checks for new conflicts and validates an in-memory write. The fictional [B01 model](B01_FAILURE_AND_RECOVERY.md) demonstrates bounded request classification and action scope. The [C01 model](C01_CONFIGURATION_RECONCILIATION.md) isolates three-way configuration reconciliation and comparison against supplied observed data. All three models use synthetic inputs; none connects to live operational systems.

## Design ownership

I defined and iteratively refined requirements, the information structure, owner boundaries, change controls, verification criteria and recovery procedures. AI-assisted tools support implementation and operation under those controls. The public models expose selected mechanisms rather than claiming to implement the complete environment.

[Operational cases](OPERATIONAL_CASE_STUDIES.md) · [Evidence and methodology](EVIDENCE_AND_METHODOLOGY.md) · [Project README](../README.md)
