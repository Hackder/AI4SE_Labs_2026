# dragon-rider-store-ember-forge/src/test/java/org/dragonrider/emberforge

Parent: [../CLAUDE.md](../CLAUDE.md)

Subfolders:
- [store/](store/CLAUDE.md): property store and RelicVault tests.

Classes:
- `CacheManagerEmberForgeTest`: extends `AbstractCacheManagerJUnitTest` (shared test suite); starts an EmberForge node via `Ignition.start()` in `@BeforeClass`, supplies a `DragonRiderCacheManagerEmberForge` wrapping it from `getCacheManager()`, closes the node in `@AfterClass`.
