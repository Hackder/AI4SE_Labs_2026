# dragon-rider-store-storm-forge/src/test/java/org/dragonrider/stormforge/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder. Store tests against an in-process StormForge instance created with default config.

- `PropertyStoreStormForgeTest`: extends `PropertyStoreTestSupport`; `@BeforeClass` creates a `PropertyStoreStormForge` and imports `dragonrider.xml`; `initPropertyStore()` returns it.
- `RelicVaultStormForgeTest`: extends `RelicVaultTestSupport`; same with `RelicVaultStormForge` and `importFeaturesFromXmlFile`.
