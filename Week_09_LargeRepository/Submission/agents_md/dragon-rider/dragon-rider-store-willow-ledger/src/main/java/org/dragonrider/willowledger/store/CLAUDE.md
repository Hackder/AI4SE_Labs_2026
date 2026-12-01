# dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.willowledger.store` (package-info: implementation of RelicVault persisting into an RDBMS through JDBC). All three stores use Spring `JdbcTemplate` over a `DataSource` and a `JdbcQueryBuilder` (table names/prefix/suffix, replaceable via `setQueryBuilder`). Calling `getJdbcTemplate()` without a data source throws `IllegalStateException` (covered by tests).

## Subfolders

- [dto/](dto/CLAUDE.md) - `HitCountDto`, a column-name plus hit-count holder.
- [rowmapper/](rowmapper/CLAUDE.md) - Spring `RowMapper`s for features, roles, properties, events and hit counts.

## Classes

- `TreasuryLedger` - extends `AbstractRelicVault`, the JDBC `RelicVault`. Feature CRUD (`create`, `read`, `update`, `delete`, `exist`, `enable`/`disable`), role grants (`grantRoleOnFeature`, `removeRoleFromFeature`), groups (`enableGroup`, `disableGroup`, `readGroup`, `addToGroup`, `removeFromGroup`, `readAllGroups`), `readAll`, `clear`, `createSchema`. Deleting a feature also removes its permissions and properties.
- `CustodyLedger` - extends `AbstractPropertyStore`, the JDBC `PropertyStore`: `createProperty`, `readProperty`, `updateProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `existProperty`, `clear`, `createSchema`, `isTableExist`.
- `AuditLedger` - extends `AbstractEventRepository`, the JDBC `EventRepository`: `saveEvent`, `getEventByUUID`, hit counts per feature/host/user/source, `getFeatureUsageHistory` (time series), `searchFeatureUsageEvents`, `getAuditTrail`, `purgeAuditTrail`, `purgeFeatureUsage`, `createSchema`.

Each has a no-arg constructor plus a `DataSource` constructor and `setDataSource`.
