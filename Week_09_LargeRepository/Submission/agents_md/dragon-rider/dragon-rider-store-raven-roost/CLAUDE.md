# dragon-rider-store-raven-roost

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose

Maven module (`org.dragon-rider:dragon-rider-store-raven-roost`, jar, parent `dragon-rider-parent` 1.8.3). "RavenRoost" is implemented on Ehcache (`net.sf.ehcache`); flip state (features, properties) is kept in Ehcache caches, optionally clustered through Terracotta. It also provides a cache-aside `DRAGONRIDERCacheManager`. `.gitignore` ignores `/target`.

## Entry points

- `org.dragonrider.store.RelicVaultRavenRoost` (features), `PropertyStoreRavenRoost` (properties), `EventRepositoryRavenRoost` (stub, does nothing).
- `org.dragonrider.cache.FeatureCacheProviderRavenRoost` (cache provider).
- `org.dragonrider.ravenroost.DragonRiderRavenRoostWrapper` (Ehcache `CacheManager` and the two named caches).

## Configuration

Each class can be built with no args (default Ehcache config from the classpath), an Ehcache `Configuration` object (e.g. a Terracotta client URL), or an XML classpath resource name. Cache names: `dragonriderCacheFeatures`, `dragonriderCacheProperties`; default TTL/TTI constants are 120. The pom runs a Terracotta server (properties-maven-plugin sets `tc.config`; tc-maven-plugin start/stop; failsafe for `*IT`) around integration tests.

## Extension points

Extend `AbstractRelicVault`, `AbstractPropertyStore`, `AbstractEventRepository`; implement `DRAGONRIDERCacheManager`; supply your own Ehcache `Configuration`.

## Sibling dependencies (pom.xml)

- `dragon-rider-core` and `dragon-rider-utils-json` (compile); `net.sf.ehcache:ehcache` 2.10.6.
- Test: `dragon-rider-test`, junit, jcl-over-slf4j, logback-classic, Terracotta toolkit runtime/api artifacts. The pom also declares Terracotta snapshot/release repositories.

## Subfolders

- [src/](src/CLAUDE.md) - `main` (stores, cache provider, wrapper) and `test`.
