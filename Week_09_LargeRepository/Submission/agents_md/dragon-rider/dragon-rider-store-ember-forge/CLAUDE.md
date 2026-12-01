# dragon-rider-store-ember-forge

Parent: [../CLAUDE.md](../CLAUDE.md)

**Purpose:** stores DragonRider feature flip state and properties in an EmberForge distributed cache grid (the pom depends on `org.apache.ignite:ignite-core`, so EmberForge is this project's renamed Ignite). It is a thin layer over the sibling `dragon-rider-store-rune-coffer` JSR-107 cache store.

**Entry points:** `org.dragonrider.emberforge.store.RelicVaultEmberForge`, `store.PropertyStoreEmberForge`, and `DragonRiderCacheManagerEmberForge`. Each can be built from defaults (`Ignition.start()`), an XML config file name, an `EmberForgeConfiguration`, or an already running `EmberForge` node.

**Configuration:** none in-module; supply a node, config object or config file name to the constructors. Caches are created TRANSACTIONAL.

**Extension points:** subclass/replace `DragonRiderCacheManagerEmberForge`; the `runecoffer/` package adapts EmberForge to `javax.cache` (`CachingProvider`/`CacheManager`).

**Dependencies (pom.xml):** parent `dragon-rider-parent` 1.8.3; sibling `dragon-rider-store-rune-coffer` (project version); `ignite-core`; test: `dragon-rider-test`, junit, logback, jcl-over-slf4j; jansi 1.11. Declares properties `jsr107.version` 1.0.0 and `ember-forge.version` 1.9.0. Java 1.8.

Subfolders:
- [src/](src/CLAUDE.md): `main/java` code and `test/` suites with sample XML.
