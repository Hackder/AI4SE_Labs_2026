# dragon-rider-store-wyvern-spring/src/main/java/org/dragonrider/wyvernspring/store

Package `org.dragonrider.wyvernspring.store`. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

All three classes take a `WyvernSpringConnection`, use a `WyvernSpringQueryBuilder` to build Jest actions and run them through `connection.execute`/`search`.

- `RelicVaultWyvernSpring` (extends `AbstractRelicVault`) - feature store: exist, create, read, readAll, enable/disable, delete, update, group and role operations. The constructor taking an extra XML file name argument just flushes the index (it does not import the file).
- `PropertyStoreWyvernSpring` (extends `AbstractPropertyStore`) - property store: existProperty, createProperty, readProperty, readAllProperties (two searches: count, then fetch all), deleteProperty, etc. Same extra-arg constructor ignores the XML name.
- `EventRepositoryWyvernSpring` (extends `AbstractEventRepository`) - audit/event store: `saveEvent`, `getEventByUUID`, `getFeatureUsageHitCount`, `getFeatureUsageHistory` (time series chart), `searchFeatureUsageEvents`.
