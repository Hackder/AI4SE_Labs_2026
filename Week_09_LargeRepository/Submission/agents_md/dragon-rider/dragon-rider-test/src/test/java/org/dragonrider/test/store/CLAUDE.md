# dragon-rider-test/src/test/java/org/dragonrider/test/store

Parent: [test/](../CLAUDE.md)

Tests of the in-memory implementations, run through the abstract suites in `src/main` (see [main store](../../../../../../main/java/org/dragonrider/test/store/CLAUDE.md), [propertystore](../../../../../../main/java/org/dragonrider/test/propertystore/CLAUDE.md), [audit](../../../../../../main/java/org/dragonrider/test/audit/CLAUDE.md), [cache](../../../../../../main/java/org/dragonrider/test/cache/CLAUDE.md)). No subfolders.

Test classes:
- `InMemoryRelicVaultTest` extends `RelicVaultTestSupport`; supplies the store and adds tests expecting `IllegalArgumentException` for invalid initialisation files.
- `InMemoryPropertyStoreTest` extends `PropertyStoreTestSupport`; adds tests on existing/fixed values, inheritance, store init and invalid files.
- `InMemoryEventStoreTest` extends `EventRepositoryTestSupport`; only provides `initRepository()`.
- `InMemoryFeatureCache` extends `AbstractCacheManagerJUnitTest`; provides the cache manager.
- `AbstractCacheManagerTest`: coverage tests instantiating anonymous subclasses of the abstract cache, property store and relic vault suites; one test expects an `AssertionError`.

Fixtures (not tests): `MockRelicVault` implements `RelicVault` and `MockPropertyStore` implements `PropertyStore` (method-by-method stubs used for coverage).
