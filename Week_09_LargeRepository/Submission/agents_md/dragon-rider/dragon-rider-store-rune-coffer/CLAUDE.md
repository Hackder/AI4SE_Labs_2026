# dragon-rider-store-rune-coffer

Maven module (jar) that stores flip state (features and properties) in a **JSR-107 (`javax.cache`) cache**, i.e. in whatever cache provider is plugged in. Parent: [../CLAUDE.md](../CLAUDE.md) (Maven parent `org.dragon-rider:dragon-rider-parent`).

## Entry points
- `org.dragonrider.store.RelicVaultRuneCoffer`: feature store.
- `org.dragonrider.store.PropertyStoreRuneCoffer`: property store.
- `org.dragonrider.cache.DragonRiderRuneCofferManager`: cache manager holding the `dragonriderFeatures` and `dragonriderProperties` caches. No event repository is provided here.

## Configuration
Pass a `DragonRiderRuneCofferManager`, or a caching provider class name, to the store constructors. The manager can be built from a `CachingProvider` instance or a provider class name.

## Extension points
Subclass `DragonRiderRuneCofferManager` and override the protected cache creation/configuration methods; any JSR-107 provider can be used.

## Dependencies (pom.xml)
- Sibling: `dragon-rider-core` (compile), `dragon-rider-test` (test).
- External: `javax.cache:cache-api` 1.1.1; test scope: `cache-ri-impl` (JSR-107 RI), `ehcache` 3.8.1, `hazelcast` 3.12.4, junit, jcl-over-slf4j, logback-classic. Properties `raven-roost.version` and `jsr107.version` are defined.

## Subfolders
- [src/](src/CLAUDE.md): main code and tests.

Other files: `.gitignore` (ignores `/target`).
