# dragon-rider-store-guild-charter

Parent: [../CLAUDE.md](../CLAUDE.md)

**Purpose:** a property store backed by Apache Commons Configuration ("guild-charter" is the renamed commons-configuration 1.10), plus the reverse adapter. It handles properties only (no feature/RelicVault store). State lives in whatever `Configuration` you supply (for example a properties file).

**Entry points:** `org.dragonrider.commonsconf.PropertyStoreGuildCharter` (Commons `Configuration` as a DragonRider `PropertyStore`) and `org.dragonrider.commonsconf.DragonCharter` (a DragonRider `PropertyStore` as a Commons `Configuration`).

**Configuration:** none in-module; pass a `Configuration` or `PropertyStore` to the constructors or setters. Limitation: values are strings, so types and fixed values are lost.

**Extension points:** use any Commons `Configuration` implementation with `PropertyStoreGuildCharter`, or any `PropertyStore` with `DragonCharter`.

**Dependencies (pom.xml):** parent `dragon-rider-parent` 1.8.3; sibling `dragon-rider-core`; `commons-configuration` 1.10 (property `guild-charter.version`); test: `dragon-rider-test`, junit, spring-test, logback, jcl-over-slf4j.

Subfolders:
- [src/](src/CLAUDE.md): `main/java` bridge classes; `test/` JUnit tests and fixtures.
