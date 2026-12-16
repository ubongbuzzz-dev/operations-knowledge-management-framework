# C01 | Preserve local decisions during a configuration change

**Synthetic example.** A project has approved a change to its data source. Since the last accepted version, a related workspace has updated its learning checkpoint, reduced its weekly hours and added an exception. Replacing the entire current configuration with the newly approved version would erase those local decisions.

| Field | Last accepted version | Current configuration | Approved revision | Proposed result |
|---|---|---|---|---|
| Data source | Legacy source | Legacy source | Public dataset | Public dataset |
| Review required | Yes | Yes | Yes | Yes |
| Local checkpoint | Checkpoint 1 | Checkpoint 2 | Checkpoint 1 | Checkpoint 2 |
| Weekly hours | 4 | 3 | 4 | 3 |
| Local exception | Absent | Preserve | Absent | Preserve |

The model compares all three versions and proposes only the approved change: use the public dataset. It keeps the later checkpoint, reduced hours and local exception. If the current and approved versions change the same field in different ways, the model flags a conflict for review and withholds the proposed configuration. If they already agree, no further change is needed.

The comparison distinguishes an absent field from a null value, and Boolean values from integers. A separate check compares the proposed result with supplied read-back data and identifies missing, extra or changed fields.

## Compare two possible results

| Example | What happens | Saved result |
|---|---|---|
| Approved change; unrelated local changes | Proposes the public dataset and keeps the local checkpoint, hours and exception. The supplied read-back matches. | [Successful reconciliation](../demos/c01/results/reconciled_result.json) |
| Both versions changed the data source differently | Reports the conflicting field and withholds the entire proposed configuration for review. | [Conflicting change](../demos/c01/results/conflict_result.json) |

```mermaid
flowchart TD
    B["Last accepted version"] --> C["Compare each field"]
    D["Current configuration"] --> C
    A["Approved revision"] --> C
    C --> Q{"Conflicting changes?"}
    Q -->|Yes| H["Report conflict; no proposal"]
    Q -->|No| P["Propose approved changes and retain local decisions"]
    P --> V["Compare supplied read-back"]
```

GitHub Actions compares both saved JSON results against fresh executions.

```bash
python -m unittest discover -s demos/c01/tests -v
python demos/c01/src/c01_reconcile.py demos/c01/fixtures/c01_synthetic_case.json
python demos/c01/src/c01_reconcile.py demos/c01/fixtures/c01_conflict_case.json
```

This is a three-way reconciliation model for flat JSON records with scalar values (individual strings, integers, Booleans or nulls). It receives a complete approved revision of the baseline rather than a partial update. It produces a proposed configuration and checks supplied results; approval, saving and resolving business conflicts remain separate decisions in the operating framework.

[Actual change-management evidence](REAL_CHANGE_EVIDENCE.md) · [Architecture](ARCHITECTURE.md) · [README](../README.md)
