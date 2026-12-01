# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/rowmapper

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.willowledger.store.rowmapper`. Spring JDBC `RowMapper` implementations that turn `ResultSet` rows into domain objects. Leaf folder, no subfolders.

## Classes

- `FeatureRowMapper` - `RowMapper<Feature>`; maps a row of the features table to a `Feature`.
- `RoleRowMapper` - `RowMapper<Integer>`; accumulates feature-uid to role-name sets, exposed via `getRoles()`.
- `CustomPropertyRowMapper` - extends `JdbcPropertyMapper`, implements `RowMapper<Property<?>>`; builds properties from custom-property rows.
- `EventRowMapper` - extends `JdbcEventMapper`, implements `RowMapper<Event>`; unmarshals an `Event` from an audit row.
- `HitCountRowMapper` - `RowMapper<HitCountDto>`; constructed with the column name to extract, yields [../dto/](../dto/CLAUDE.md) `HitCountDto`.

Used by `TreasuryLedger`, `CustodyLedger` and `AuditLedger` in [../](../CLAUDE.md).
