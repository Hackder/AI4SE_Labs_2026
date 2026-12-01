# dragon-rider-store-raven-roost/src/main/java/org/dragonrider/ravenroost

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.ravenroost`: shared plumbing for the Ehcache-based stores. Leaf folder.

## Classes

- `DragonRiderRavenRoostWrapper` - final class that lazily creates an Ehcache `CacheManager` and exposes the two caches `getCacheFeatures()` and `getCacheProperties()` (named `dragonriderCacheFeatures` / `dragonriderCacheProperties`, added if missing). Constructors: no-arg (`CacheManager.create()`, expects the default config on the classpath), `Configuration` (programmatic, e.g. Terracotta), or an XML classpath resource name (throws `IllegalArgumentException` if not found). Used by the stores in [../store/](../store/CLAUDE.md).
- `DRAGONRIDERRavenRoostConstants` - constants: default time-to-live and time-to-idle (120), and the two cache names.
