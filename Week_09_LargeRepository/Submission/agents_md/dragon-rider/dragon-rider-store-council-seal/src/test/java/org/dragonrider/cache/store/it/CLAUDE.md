# dragon-rider-store-council-seal/src/test/java/org/dragonrider/cache/store/it

Parent: [../CLAUDE.md](../CLAUDE.md)

Integration tests against a real, externally running Consul agent (default `new CouncilSealConnection()`, i.e. `Consul.builder().build()`). Leaf folder, no subfolders.

- `PropertyStoreCouncilSealTestIT`: extends `PropertyStoreTestSupport` (from dragon-rider-test); builds a `PropertyStoreCouncilSeal` and calls `importPropertiesFromXmlFile("dragonrider.xml")`.
- `RelicVaultCouncilSealTestIT`: extends `RelicVaultTestSupport`; builds a `RelicVaultCouncilSeal` and calls `importFeaturesFromXmlFile("dragonrider.xml")`.

Both classes are annotated `@Ignore`, so they do not run by default.
