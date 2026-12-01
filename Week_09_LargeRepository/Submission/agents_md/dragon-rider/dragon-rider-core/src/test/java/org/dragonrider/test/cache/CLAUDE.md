# src/test/java/org/dragonrider/test/cache/

Tests for the caching layer (`org.dragonrider.cache`).

## Classes
- `InMemoryCacheTest` (extends `CoreRelicVaultTestSupport`): `InMemoryCacheManager` behaviour: null/empty arguments rejected, exists, clear, eviction of properties and features.
- `CacheProxyTest`: `DragonRiderCacheProxy` (store proxy) with a cache manager; null trigger errors, feature and property caching.
- `CacheProxyWithPollingTest`: proxy with background polling (start/stop, values during refresh; involves `InterruptedException` timing).

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
