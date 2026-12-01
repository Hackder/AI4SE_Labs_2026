# dragon-rider-store-council-seal

Parent: [../CLAUDE.md](../CLAUDE.md)

**Purpose:** stores DragonRider feature flip state (RelicVault) and properties in a Consul key/value store ("council seal" is this project's name for Consul).

**Entry points:** `org.dragonrider.councilseal.CouncilSealConnection` (Consul-backed `KeyValueDriver<String,String>`), `store.RelicVaultCouncilSeal`, `store.PropertyStoreCouncilSeal`. Values are JSON strings. Keys live under `DRAGONRIDER/FEATURES/`, `DRAGONRIDER/PROPERTIES/` (see `CouncilSealConstants`), with comma-separated name dictionaries at `DRAGONRIDER/FEATURES_DICTIONARY` and `DRAGONRIDER/PROPERTIES_DICTIONARY`.

**Configuration:** pass your own `com.orbitz.consul.Consul` to `CouncilSealConnection(Consul)`; the no-arg constructor uses the Consul client's defaults. No config files in this module.

**Extension points:** `CouncilSealConnection` exposes the `AgentClient`, `HealthClient` and `KeyValueClient`; the stores build on the generic `KeyValueRelicVault` / `KeyValuePropertyStore` base classes from core.

**Dependencies (pom.xml):** parent `dragon-rider-parent` 1.8.3; siblings `dragon-rider-core` and `dragon-rider-utils-json` (project version); `dragon-rider-test` (test scope); `com.orbitz.consul:consul-client` 0.14.0; Jackson 2.10.0 (annotations, core, databind, guava datatype); test: junit, `embedded-consul` 0.3.1, logback, jcl-over-slf4j; jansi 1.11. Compiles for Java 1.8.

Subfolders:
- [src/](src/CLAUDE.md): `main/java` production code, `test/` ignored Consul tests and sample XML.
