# dragon-rider-store-ember-forge/src/test/java/org/dragonrider/emberforge/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder. Store tests against an in-process EmberForge node.

- `PropertyStoreEmberForgeTest`: extends `PropertyStoreTestSupport`; `@BeforeClass` starts a node with `Ignition.start()`, `initPropertyStore()` builds a `PropertyStoreEmberForge` and imports `dragonrider.xml`; `@AfterClass` closes the node.
- `RelicVaultEmberForgeTest`: same pattern with `RelicVaultTestSupport`, `RelicVaultEmberForge` and `importFeaturesFromXmlFile`.
