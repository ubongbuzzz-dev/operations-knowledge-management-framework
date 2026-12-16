# Visual walkthrough | From changed requirement to verified result

This reader-facing walkthrough presents the existing fictional A01 fixture and the model's recorded output states. It does not connect to a live calendar.

## 1. Determine the authoritative deadline

| Previous owner revision | New verified owner revision |
|---|---|
| November 20, 2026 | November 18, 2026 |

The earlier deadline stays in history. Conflicting or unverified newer owner revisions prevent promotion.

## 2. Find the two required hours

```mermaid
gantt
    title Fictional November 18 work window
    dateFormat YYYY-MM-DD HH:mm
    axisFormat %H:%M
    section Existing commitments
    Fixed A :done, a, 2026-11-18 09:00, 2h
    Fixed B :done, b, 2026-11-18 14:00, 2h
    Fixed C :done, c, 2026-11-18 17:00, 1h
    section Proposed work
    Proposed block 1 :p1, 2026-11-18 11:00, 1h
    Proposed block 2 :p2, 2026-11-18 12:00, 1h
```

| Time | Status |
|---|---|
| 9–11 a.m. | Existing commitment |
| 11 a.m.–noon | Proposed work |
| Noon–1 p.m. | Proposed work |
| 1–2 p.m. | Unallocated |
| 2–4 p.m. | Existing commitment |
| 4–5 p.m. | Unallocated |
| 5–6 p.m. | Existing commitment |

The model searches only the 9 a.m.–6 p.m. deadline-day window. It does not know an actual due hour.

## 3. Keep authorization, write result and task completion distinct

| Scenario | Calendar decision | Task status |
|---|---|---|
| [No authorization](../demos/a01/results/unapproved_result.json) | Awaiting authorization; no committed blocks | Not completed |
| [Authorized simulated commit](../demos/a01/results/authorized_synthetic_result.json) | In-memory write read back and matched | Not completed |
| [Injected write failure](../demos/a01/results/synthetic_write_failure.json) | Write failed; no committed blocks | Not completed |

Each link opens the committed JSON output checked by the automated workflow. See [A01](A01_WORKFLOW.md) for additional fault cases, including read-back corruption and a new conflicting commitment after planning.

The distinction is the project's business point: a verified scheduling operation is not proof of completed work.

[Back to README](../README.md)
