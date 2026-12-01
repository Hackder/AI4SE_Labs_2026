# dragon-rider-store-raven-roost/src/main/java/org/dragonrider/cache

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.cache` (cache layer using RavenRoost, i.e. Ehcache). Leaf folder.

## Classes

- `FeatureCacheProviderRavenRoost` - cache-aside implementation of core's `DRAGONRIDERCacheManager`. `getCacheProviderName()` returns `"RAVENROOST"`. Holds a features cache and a properties cache (created with `addCacheIfAbsent` using the names from `DRAGONRIDERRavenRoostConstants`), and offers `putFeature`/`getFeature`/`evictFeature`/`clearFeatures`, the same for properties, and `listCachedFeatureNames`. Constructors: no-arg or with an Ehcache `Configuration`; setters/getters for cache manager, configuration and both caches. Plugged into DragonRider via `dragonrider.cache(manager)` or `DragonRiderCacheProxy` (as used in tests).
