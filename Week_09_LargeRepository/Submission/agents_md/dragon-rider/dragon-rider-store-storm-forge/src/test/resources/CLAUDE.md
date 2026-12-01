# dragon-rider-store-storm-forge/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder, three files:
- `dragon-rider.xml`: sample features/properties (schema `dragon-rider-1.4.0.xsd`); imported as `dragonrider.xml` by `PropertyStoreStormForgeTest` and `RelicVaultStormForgeTest`. Identical to the ember-forge copy.
- `storm-forge-config.xml`: a default-style StormForge (Hazelcast-derived) cluster config: group `dev`, port 5701 with auto-increment, multicast join enabled, tcp-ip and cloud join disabled. Not referenced by any test class in this module (tests use the no-arg `CacheManagerStormForge`).
- `logback.xml`: test logging; console appender, WARN level for root and `org.dragon-rider`.
