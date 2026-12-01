# dragon-rider-store-raven-roost/src/test/java/org/dragonrider/cache

Parent: [../CLAUDE.md](../CLAUDE.md)

Tests of `FeatureCacheProviderRavenRoost`. Leaf folder.

- `RavenRoostCacheManagerTest` - extends core's `AbstractCacheManagerJUnitTest`, supplying a `FeatureCacheProviderRavenRoost`.
- `RavenRoostCacheManagerTest2` - in-memory `DragonRider` with `cache(cacheManager)`: checks that `check`, create, enable and delete update/evict the cached feature names.
- `RavenRoostCacheProviderTest` - extends `RelicVaultTestSupport`; runs the vault test suite through `DragonRiderCacheProxy` wrapping in-memory stores plus the cache; also exercises the `Configuration` constructor and getters/setters.
- `RavenRoostCacheProviderBisTest` - same proxy setup but extends `PropertyStoreTestSupport`, plus a check of cached property names.

The tests load `test-ravenroostProvider.xml` by that name; see [../../../../resources/](../../../../resources/CLAUDE.md).
