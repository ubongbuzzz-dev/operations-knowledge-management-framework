# Visual walkthrough | From changed requirement to verified result

Follow the A01 synthetic scheduling example without running Python. The links below show the model's saved outputs.

## 1. Confirm which deadline is current

| Previous owner revision | New verified owner revision |
|---|---|
| November 20, 2026 | November 18, 2026 |

The earlier deadline stays in the decision history. If a newer owner update is unverified or competing current versions disagree, the model stops for review.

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
| 1–2 p.m. | Available |
| 2–4 p.m. | Existing commitment |
| 4–5 p.m. | Available |
| 5–6 p.m. | Existing commitment |

The example uses a 9 a.m.–6 p.m. planning window on November 18, without a specific due hour.

## 3. Check approval, scheduling and task status separately

| Scenario | Calendar decision | Task status |
|---|---|---|
| [No authorization](../demos/a01/results/unapproved_result.json) | Awaiting authorization; no committed blocks | Not completed |
| [Authorized simulated commit](../demos/a01/results/authorized_synthetic_result.json) | In-memory write read back and matched | Not completed |
| [Injected write failure](../demos/a01/results/synthetic_write_failure.json) | Write failed; no committed blocks | Not completed |

Each link opens a saved JSON result checked by the automated tests. See [A01](A01_WORKFLOW.md) for additional failure scenarios, including an incorrect saved result and a new conflicting commitment.

The calendar can confirm that work has been scheduled. The project owner separately confirms whether the work is complete.

## Explore the other controls

[B01: Select the correct earlier work](B01_FAILURE_AND_RECOVERY.md) shows how different requests lead to review, clarification or a new task. [C01: Reconcile configurations](C01_CONFIGURATION_RECONCILIATION.md) compares successful reconciliation with a conflict that blocks the proposal.

[Back to README](../README.md)
