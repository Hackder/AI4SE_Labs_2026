# dragon-rider-store-ember-forge/src/main/java/org/dragonrider/emberforge/runecoffer

Parent: [../CLAUDE.md](../CLAUDE.md)

A minimal JSR-107 (`javax.cache`) adapter over an EmberForge node. Leaf folder.

- `EmberForgeCachingProviderImpl`: implements `CachingProvider`; holds the `EmberForge` node and a single `EmberForgeCachingManagerImpl`. Default URI comes from the connector configuration host; `isSupported` returns false; `close` closes the node.
- `EmberForgeCachingManagerImpl`: implements `CacheManager`. `createCache` sets the name, forces `CacheAtomicityMode.TRANSACTIONAL`, and calls `getOrCreateCache`; `getCache(...)` variants delegate to it; `getCacheNames` returns the DragonRider features and properties cache names (`DragonRiderRuneCofferManager.CACHENAME_FEATURES/PROPERTIES`); `destroyCache` and `close` delegate to the node. `enableManagement`, `enableStatistics`, `isClosed`, `unwrap` throw `UnsupportedOperationException`.
