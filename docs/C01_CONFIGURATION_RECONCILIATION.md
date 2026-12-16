# C01 | Preserve local decisions during a configuration change

**Synthetic executable case.** A centrally approved data-source change must be reconciled with the configuration actually in use. The destination has valid local checkpoint, resource and exception changes. Replacing it wholesale with the approved baseline revision would silently undo them.

| Field | Accepted baseline | Actual destination | Approved baseline revision | Proposed result |
|---|---|---|---|---|
| Data source | Legacy source | Legacy source | Public dataset | Public dataset |
| Review required | Yes | Yes | Yes | Yes |
| Local checkpoint | Checkpoint 1 | Checkpoint 2 | Checkpoint 1 | Checkpoint 2 |
| Weekly hours | 4 | 3 | 4 | 3 |
| Local exception | Absent | Preserve | Absent | Preserve |

Only the approved delta is applied to the proposed candidate. When destination and approved revision change the same field differently, the model returns a conflict and no candidate. Identical concurrent changes need no reapplication. Missing fields, nulls and Boolean/integer values remain distinct. The model checks a separately specified observed record against the proposal, reporting any missing, extra or different field.

```bash
python -m unittest discover -s demos/c01/tests -v
python demos/c01/src/c01_reconcile.py demos/c01/fixtures/c01_synthetic_case.json
```

This demonstrates three-way reconciliation and comparison of supplied read-back data. It does not establish approval, write to a real configuration, perform file persistence or resolve business conflicts automatically. Inputs are synthetic flat JSON objects with scalar values; actual records are structured documents and require owner-aware interpretation. The approved snapshot is a full baseline revision, not a partial patch.

[Actual change-management evidence](REAL_CHANGE_EVIDENCE.md) · [Architecture](ARCHITECTURE.md) · [README](../README.md)
