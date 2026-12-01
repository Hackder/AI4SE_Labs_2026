# dragon-rider-store-rune-coffer/src/main/java/org/dragonrider/cache

Package `org.dragonrider.cache`. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `DragonRiderRuneCofferManager` (implements core `DRAGONRIDERCacheManager`): wraps a JSR-107 (`javax.cache`) `CacheManager` and holds two caches, `dragonriderFeatures` (`CACHENAME_FEATURES`) and `dragonriderProperties` (`CACHENAME_PROPERTIES`). Constructors: no-arg (not initialised; tests expect `IllegalArgumentException` on use), by `CachingProvider`, or by provider class name (`initCachingProvider`). Offers put/get/evict/clear for features and properties, `listCachedFeatureNames`/`listCachedPropertyNames`, native cache accessors, `getCacheProviderName`, and protected hooks (`createCacheForFeatures`, `createCacheForProperties`, `getFeatureCacheConfiguration`, `getPropertyCacheConfiguration`) that subclasses can override to tune `MutableConfiguration`.
- `package-info.java`: package javadoc only.
