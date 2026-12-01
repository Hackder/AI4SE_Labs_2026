# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/dto

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.willowledger.store.dto`. Leaf folder, no subfolders.

## Classes

- `HitCountDto` - serializable pair of a column name (`columnName`) and a `MutableHitCount` (`hitcount`), with getters/setters. It is the row type produced by `HitCountRowMapper` (in [../rowmapper/](../rowmapper/CLAUDE.md)), used when `AuditLedger` computes hit counts over a column of the audit table.
