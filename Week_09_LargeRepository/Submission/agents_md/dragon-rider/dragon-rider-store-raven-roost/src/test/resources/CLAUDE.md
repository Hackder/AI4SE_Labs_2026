# dragon-rider-store-raven-roost/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Test fixtures; leaf folder. Used by tests in [../java/](../java/CLAUDE.md).

- `raven-roost.xml` - Ehcache config (`<raven-roost>` root) with a `defaultCache`: 10000 entries, TTL/TTI 120 s, no disk overflow, LRU. Tests ask for `"ravenroost.xml"`, a different spelling than this filename.
- `tc-config.xml` - Terracotta server config (server on localhost, tsa-port 9510, data/log dirs under `target/terracotta`). Pointed to by the pom through the `tc.config` system property for the integration phase.
- `test-raven-roostProvider.xml` - `<dragon-rider>` XML with sample features (AwesomeFeature, first, second, third, forth, groups GRP0/GRP1, roles, an expression flip strategy) and typed properties (a to l). Tests load it as `test-ravenroostProvider.xml` into in-memory stores for the cache-provider tests.
- `dragon-rider.xml` - `<features>` XML with the same sample features; loaded by `RelicVaultRavenRoostTest` and the Terracotta IT.
- `dragon-rider-properties.xml` - `<properties>` XML with properties a to g; tests load it as `dragonrider-properties.xml` in `PropertyStoreRavenRoostTest`.
