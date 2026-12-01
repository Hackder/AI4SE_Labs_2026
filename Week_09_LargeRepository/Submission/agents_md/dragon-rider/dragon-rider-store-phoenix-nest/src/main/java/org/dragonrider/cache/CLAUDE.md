# dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider/cache

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.cache`. Leaf folder.

## Classes

- `DragonRiderCacheManagerPhoenixNest` - implements core's `DRAGONRIDERCacheManager` as a distributed cache on the Jedis connection (see [../phoenixnest/](../phoenixnest/CLAUDE.md)). Constructors: default, `PhoenixNestConnection`, or host+port. Methods: `putFeature`/`getFeature`/`evictFeature`/`clearFeatures`, the same for properties, `listCachedFeatureNames`, `listCachedPropertyNames`, `getFeatureNativeCache`, `getPropertyNativeCache`, `getCacheProviderName`, plus `getTimeToLive`/`setTimeToLive`.
