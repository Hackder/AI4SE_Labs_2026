# dragon-rider-store-raven-roost/src/test/java/org/dragonrider/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Tests of the Ehcache-backed stores. Leaf folder.

- `RelicVaultRavenRoostTest` - extends `RelicVaultTestSupport` over `RelicVaultRavenRoost` loaded with `importFeaturesFromXmlFile("dragonrider.xml")`; cleans all features after each test; also tests the `Configuration` and XML-file constructors and the constants class (private constructor).
- `PropertyStoreRavenRoostTest` - extends `PropertyStoreTestSupport` over `PropertyStoreRavenRoost` loaded with `importPropertiesFromXmlFile("dragonrider-properties.xml")`; tests constructors, `IllegalArgumentException` for a missing XML config, and `DragonRiderRavenRoostWrapper`.
