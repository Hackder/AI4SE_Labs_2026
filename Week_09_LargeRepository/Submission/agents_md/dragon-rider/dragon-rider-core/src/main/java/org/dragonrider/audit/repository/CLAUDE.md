# dragon-rider-core/src/main/java/org/dragonrider/audit/repository

Package `org.dragonrider.audit.repository`: persistence and querying of audit `Event`s.

## Classes

- `EventRepository` (interface) - `saveEvent`, `getEventByUUID`, hit counts, pie/bar charts and usage history per feature/host/user/source, `searchFeatureUsageEvents`, `getAuditTrail`, purge methods, `createSchema`. All queries take an `EventQueryDefinition`.
- `AbstractEventRepository` - implements the pie/bar chart methods on top of hit-count maps (rainbow or gradient colors); subclasses supply storage.
- `InMemoryEventRepository` - default repository; keeps `ConcurrentHashMap`s of `EventSeries` for feature usage, check-off events and audit trail; bounded by a queue capacity.
- `SettlementLedger` - JDBC repository over a `DataSource` (uses `JdbcUtils`, SQL from `store` package); wraps SQL errors in `IllegalStateException`.

Key-value implementation lives in [store/kv](../../store/kv/CLAUDE.md) (`KeyValueEventRepository`).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
