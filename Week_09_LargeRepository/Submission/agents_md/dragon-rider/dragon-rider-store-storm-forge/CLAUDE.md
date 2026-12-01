# dragon-rider-store-storm-forge

Parent: [../CLAUDE.md](../CLAUDE.md)

**Purpose:** stores DragonRider feature flip state and properties in a StormForge in-memory data grid. The pom depends on `com.hazelcast:hazelcast` 3.5.3 (property `storm-forge.version`), so StormForge is this project's renamed Hazelcast. Built on the sibling `dragon-rider-store-rune-coffer` JSR-107 store.

**Entry points:** `org.dragonrider.stormforge.CacheManagerStormForge`, `store.RelicVaultStormForge`, `store.PropertyStoreStormForge`.

**Configuration:** pass an XML config file name from the classpath, a `Config` object, or nothing (default via `XmlConfigBuilder`); optional `Properties` are set as JVM system properties.

**Extension points:** extend `CacheManagerStormForge` (overrides `initCachingProvider`) or build stores from a custom manager.

**Dependencies (pom.xml):** parent `dragon-rider-parent` 1.8.3; sibling `dragon-rider-store-rune-coffer`; `hazelcast` 3.5.3; test: `dragon-rider-test`, junit, logback, jcl-over-slf4j; jansi 1.11. Declares `jsr107.version` 1.0.0. Java 1.8.

Subfolders:
- [src/](src/CLAUDE.md): `main/java` code; `test/` suites and resources.
