# dragon-rider-core/src/main/java/org/dragonrider/store

Package `org.dragonrider.store`: `RelicVault` (feature store) implementations and JDBC helpers.

## Classes

- `AbstractRelicVault` - shared logic: XML import, enable/disable, role grants, group operations via `readAll`, `createSchema`.
- `InMemoryRelicVault` - default store; `LinkedHashMap` of features plus group map; seeded from XML file/stream or map. Not synchronized.
- `RelicLedger` - JDBC store over a `DataSource` (optional XML seed); creates schema.
- `JdbcQueryBuilder` - table names (prefix default `DRAGONRIDER_`, optional suffix/schema) and CREATE TABLE statements for features, roles, custom properties, properties, audit.
- `JdbcStoreConstants` - SQL strings against `DRAGONRIDER_FEATURES` etc.
- `JdbcFeatureMapper`, `JdbcEventMapper` - `ResultSet` to `Feature` / `Event`.

DDL scripts are in `src/main/resources`.

## Subfolders

- [kv/](kv/CLAUDE.md) - generic key-value driver and stores.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
