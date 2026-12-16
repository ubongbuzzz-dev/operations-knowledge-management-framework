# Operational case studies | Problems, decisions and results

These three cases show how I applied the framework to real coordination problems. They draw on dated internal operating records, with private details removed. The linked Python examples use synthetic inputs to demonstrate the relevant design rules.

## Case 1 — Data integration and resource coordination

**Problem.** Course requirements, deadlines and scheduled work were stored across separate sources. Duplicate calendar entries could distort the workload, date-only deadlines could be mistaken for timed commitments, and competing responsibilities could create scheduling conflicts.

**What I did.** I designed a process to turn a Canvas calendar export into a structured deadline register. I retained unique source identifiers and links, separated date-only records from timed entries, converted timed entries from UTC to Central Time and checked the export against current course requirements. I used SHA-256 fingerprints to compare source snapshots. For calendar review, I distinguished real scheduling conflicts from informational markers, intentional alternatives and activities that could occur during an existing commitment.

**Results.**

| Checkpoint | Evidence |
|---|---|
| October 13, 2026 — source normalization | 334 unique calendar entries across eight courses: 296 assignment-type and 38 course-calendar-type. |
| Timestamp classification | 308 date-only entries and 26 literal timestamps; source identifiers and links retained. |
| October 21, 2026 — calendar audit | 292 active events across five query windows through November 22: 288 timed events and four date markers. |
| Reconciled calendar state | Zero unintended overlaps between executable timed commitments at the verification checkpoint. |

**Why it matters.** Reliable resource planning starts with reliable data. The register preserves the connection to original sources (data lineage), and the calendar audit shows how those requirements were checked against available time. The source export and calendar audit are separate datasets from different dates.

[See A01 — deadline coordination](A01_WORKFLOW.md)

## Case 2 — Incident recovery and controlled releases

**Problem.** Long-running projects accumulated decisions, dependencies and unfinished work. When a conversation reached its limit, a replacement could lose important decisions, use outdated requirements or restart the wrong task.

**What I did.** I designed the layered information structure and a recovery process that records exactly where work stopped, preserves original records and checks a replacement before putting it into use. I established version controls, rollback copies and read-back checks for updates to governing documents. I also separated recovering a conversation from authorizing its next action.

**Results.**

- November 4: recovered a 21,208-line archive with recorded byte-integrity checks. A controlled release installed three governing documents and verified that the saved versions matched the approved files.
- A replacement conversation still selected the wrong task. I traced the failure to how it interpreted the request rather than missing information and directed a targeted correction.
- December 13: recovered a 24,567-line archive, reconciled governing records and preserved the exact stopping point. The replacement passed a seven-check dry run with no outstanding mandatory repairs before activation.

**Why it matters.** The cases demonstrate incident diagnosis, recovery planning, change control and verification before a new version is put into use. The second recovery provides an additional documented checkpoint for the improved process.

[See B01 — context selection and recovery](B01_FAILURE_AND_RECOVERY.md)

## Case 3 — Managing changes across independent projects

**Problem.** A central decision can affect several independently maintained workspaces. Replacing current records with a revised older version could erase valid local decisions. Changing connected systems without checking their actual requirements could create unnecessary work.

**What I did.** After an earlier configuration update dropped an approved exception, I designed a three-way reconciliation process: compare the last accepted version, the actual version in use and the approved changes. On December 13, a change to an analytics project's data-source requirement affected four workspaces. I identified which records needed updating, directed targeted changes, preserved local learning and scheduling decisions, and required verification of the saved records and an assessment of downstream calendar impact.

**Results.**

- Updated 12 governing records across four owner workspaces and checked each saved record against the prepared update.
- Preserved all 871,101 bytes of prior record content, including unaffected local checkpoints and operating constraints.
- Reviewed 184 calendar events, including 26 relevant learning and project entries. None contained the replaced requirement, so the existing schedule needed no changes.

**Why it matters.** The case shows how to coordinate a requirement change, protect valid local configuration, verify implementation and avoid disrupting connected systems unnecessarily.

[Follow the real evidence](REAL_CHANGE_EVIDENCE.md) · [See C01 — configuration reconciliation](C01_CONFIGURATION_RECONCILIATION.md)

## Scale of the framework

The December 14 inventory recorded 15 standardized workspace packages with 90 core documents, including packages at different stages. Across these cases, I defined requirements, designed the controls, directed AI-assisted implementation and reviewed the results.

[Evidence and measurement details](EVIDENCE_AND_METHODOLOGY.md) · [Architecture](ARCHITECTURE.md) · [Project README](../README.md)
