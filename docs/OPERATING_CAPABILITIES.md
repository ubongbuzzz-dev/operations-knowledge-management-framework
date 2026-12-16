# Operating capabilities | What the framework manages

The system brings together eight capabilities that support each other. I designed them around real requirements from academic work, career development, technical learning, leadership, research and personal logistics. Each capability has a defined purpose, operating method and place in the overall system.

## 1. Information and knowledge management

**Purpose:** Keep the right requirements, decisions and evidence available as work changes.

I standardized six core records per workspace, separated current operating information from deeper decision history and original sources, and defined which sources take priority for current work versus historical recovery. Earlier decisions remain available with their reasoning, corrections and exceptions. New work uses relevant current records without loading every historical interaction.

The December 14 inventory documented 15 packages and 90 core documents. Additional source documents, exports and project-specific records support them. [Information architecture](ARCHITECTURE.md)

## 2. Systems integration and cross-platform delegation

**Purpose:** Make separately managed projects and tools work together without losing their distinct responsibilities.

I defined a central strategy layer, specialized workspace owners and standardized ways to pass requirements to scheduling. A work request carries its owner, deadline, estimated effort, dependencies, priority, readiness and status. Scheduling checks real availability; project owners retain authority over the requirements and completion.

For work across AI platforms, I created portable, versioned context packages that carry the applicable strategy, evidence, instructions and decision criteria. ChatGPT and Claude can serve different research, evaluation, preparation and verification roles. Separate application tracking preserves actual recruiting decisions and status.

When changing a configuration, I compare the last accepted version, the current version in use and the approved update. This prevents an older central copy from erasing valid local decisions. [C01 example](C01_CONFIGURATION_RECONCILIATION.md) · [Real change evidence](REAL_CHANGE_EVIDENCE.md)

## 3. Program and project management

**Purpose:** Turn long-term goals into coordinated work that fits actual capacity.

I designed a professional-development program spanning technical and business foundations, career readiness, communication and portfolio projects. The original November design evaluated 44 proposed initiatives, turning a broad set of goals into a staged program. I classified initiatives by priority, value, prerequisites, feasibility and readiness, with conditional or deferred work kept distinct from active commitments.

A central roadmap establishes the order and purpose of the work. Dedicated workspaces manage their own execution, evidence and stopping points. Requirements pass to scheduling only when appropriate; changing a goal does not automatically start the associated project. This allows the program to adapt to academic demands and available time without losing its long-term direction.

## 4. Resource planning and scheduling

**Purpose:** Match real work requirements to time, energy and commitments.

The scheduling system uses eight course demand interfaces alongside independent learning, employment, leadership, travel and personal commitments. I designed it to distinguish fixed, conditional and flexible work; due dates from reserved execution time; and competing tasks from work that may legitimately fit within another commitment.

The system uses current owner requirements, actual calendar availability, effort estimates, deadlines and dependencies. It identifies insufficient capacity and competing priorities rather than scheduling every requested activity automatically. It also distinguishes time during employment that may be available conditionally from protected off-duty focus time.

The system processed 334 source calendar entries and separately audited 292 scheduled events. Historical operating records also document a daily schedule automation and a weekly 14-day calendar quality watch designed to surface material issues. These are separate planning and monitoring roles. [Data and scheduling case](OPERATIONAL_CASE_STUDIES.md) · [A01 example](A01_WORKFLOW.md)

## 5. Research and decision support

**Purpose:** Make better decisions using relevant evidence, actual constraints and appropriate tools.

I developed a Global Research, Evidence, Tool Selection and Execution Standard. It requires research proportionate to the decision, comparison of credible sources, consideration of source dates and applicability, and integration of external information with current project evidence. It preserves the reasoning behind consequential decisions, including alternatives, tradeoffs and unresolved questions.

For complex work, I compare AI-only, combined AI/external-tool and external-first approaches by outcome quality, reliability, independent skill development, time and cost, privacy, accessibility and transferability. This directs work to the most suitable environment instead of automatically using one platform for every task.

The same approach supports opportunity screening, independent research, project selection and deliverable evaluation. I retain control of application and commitment decisions.

## 6. Governance, quality assurance and continuous improvement

**Purpose:** Ensure that approved work is carried out correctly and that reported status reflects actual results.

I defined source ownership, approval boundaries, acceptance criteria and checks appropriate to each deliverable. A calendar reservation, saved document, submitted task and independently demonstrated skill have different evidence requirements. Verification considers coverage, correct version, logic, dependencies, content integrity and the way a finished artifact will actually be used.

I use observed failures to improve the rules. A November review examined reports from four academic workspaces; a separate six-task retrospective evaluated first-pass quality, verification, corrective effort and outcomes. The findings led to targeted improvements in context selection, scope, preservation of decisions and finished-artifact checks.

Repository controls also include restricted CI permissions, checkout credential handling, exclusion of private working files and versioned release review. [Quality cases](OPERATIONAL_CASE_STUDIES.md) · [Evidence register](EVIDENCE_AND_METHODOLOGY.md)

## 7. Operational continuity and recovery

**Purpose:** Keep complex work moving when conversations reach limits, records change or an operation is interrupted.

I designed a reusable Universal Continuity Protocol, a companion Playbook and a Launcher Reference. Together they define workspace creation, adoption, source recovery, synchronization, health checks, migration and activation of replacement conversations. The process records the exact stopping point, outstanding request, available evidence, decisions and next approved action.

When work is interrupted, it distinguishes completed, incomplete and uncertain actions before resuming. Releases preserve rollback copies and stable file paths, compare installed files against approved versions using SHA-256 fingerprints, and test replacement workflows before activation.

The November and December archive recoveries, the three-file November release and subsequent corrective controls demonstrate the method in actual use. [Recovery and release cases](OPERATIONAL_CASE_STUDIES.md) · [B01 example](B01_FAILURE_AND_RECOVERY.md)

## 8. Independent learning systems

**Purpose:** Manage skill development based on actual understanding and independent performance rather than attendance or completed assignments alone.

I designed separate Python, SQL and Excel learning environments with structured lessons, guided practice, independent exercises, feedback, explanation, transfer to unfamiliar problems, delayed retention and targeted correction. Each owner preserves the learner's exact checkpoint and decides when evidence supports progression.

On October 12 I created a reusable learning-system transfer kit with Python and SQL reference dossiers, a start guide, shared playbook and local assessment requirements. The receiving workspace adapts the shared method to its actual state rather than replacing valid local decisions.

The December 13 requirements change demonstrates how these learning systems connect to central strategy and scheduling while preserving their own instructional authority. [Real change evidence](REAL_CHANGE_EVIDENCE.md)

## Where the framework is used

| Operational domain | Example of use |
|---|---|
| Academic operations | Instructor requirements, assignment and exam status, grade evidence, course deadlines and project delivery. |
| Technical learning | Independent learning plans, skill evidence and progression decisions. |
| Career and program strategy | Role research, recruiting criteria, portable context, portfolio planning and prioritization. |
| Scheduling and execution | Capacity, deadlines, competing commitments, calendar verification and reminders. |
| Organizational leadership | Funding, presentations, materials and event-related project coordination. |
| Business research | Source validation, research plans, analysis and deliverable requirements. |
| Personal logistics | Travel dependencies, cost comparisons, constraints, itinerary planning and post-trip reconciliation. |

The shared architecture lets each domain retain the requirements specific to its work. The public cases provide representative evidence of its application.

[Actual operating artifacts](OPERATING_ARTIFACTS.md) · [Architecture](ARCHITECTURE.md) · [Operational cases](OPERATIONAL_CASE_STUDIES.md) · [README](../README.md)
