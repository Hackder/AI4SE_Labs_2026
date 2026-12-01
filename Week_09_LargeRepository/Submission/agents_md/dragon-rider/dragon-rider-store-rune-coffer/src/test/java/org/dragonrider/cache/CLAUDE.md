# dragon-rider-store-rune-coffer/src/test/java/org/dragonrider/cache

Cache manager tests. Parent: [../CLAUDE.md](../CLAUDE.md).

Subfolders:
- [store/](store/CLAUDE.md): `RelicVault` store tests.

Files:
- `FeatureCacheProviderRuneCofferRITest`: extends core `AbstractCacheManagerJUnitTest` using `DragonRiderRuneCofferManager` with the JSR-107 RI provider; adds tests for property cache, feature cache, and `IllegalArgumentException` when the no-arg manager is not initialised.
- `FeatureCacheProviderRavenRoostTest`: same base class with `org.ravenroost.jsr107.RavenRoostCachingProvider` (this provider is not declared in the module pom, only a `raven-roost.version` property).
