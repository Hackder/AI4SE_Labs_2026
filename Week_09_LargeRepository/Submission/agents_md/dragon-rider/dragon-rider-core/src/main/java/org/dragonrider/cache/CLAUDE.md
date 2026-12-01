# dragon-rider-core/src/main/java/org/dragonrider/cache

Package `org.dragonrider.cache`: caching layer in front of external feature/property stores.

## Classes

- `DRAGONRIDERCacheManager` (interface) - put/get/evict/clear features and properties, list cached names, expose native caches, provider name. Extension point for other cache providers.
- `InMemoryCacheManager` - default implementation using `WeakHashMap`s of `InMemoryCacheEntry`; optional time-to-live in the constructor.
- `InMemoryCacheEntry<T>` - serializable entry with insertion date and TTL (`hasReachTimeToLive()`).
- `DragonRiderCacheProxy` - implements both `RelicVault` and `PropertyStore`; serves reads from the cache, delegates writes to target stores; `startPolling(delay)` / `stopPolling()`.
- `Store2CachePollingScheduler` - daemon single-thread `ScheduledExecutorService` running the worker (default polling delay 10000 ms, initial delay 0).
- `Store2CachePollingWorker` - `Runnable` that reloads all features and properties from the source stores into the cache (clear then put); errors are caught.

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
