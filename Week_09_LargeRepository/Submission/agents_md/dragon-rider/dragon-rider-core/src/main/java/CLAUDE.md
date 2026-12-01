# dragon-rider-core/src/main/java

Java source root of module `dragon-rider-core` (a feature-toggle engine; jar with parent `dragon-rider-parent` 1.8.3). The pom has no compile dependencies beyond the JDK; only test dependencies (junit, hsqldb, commons-dbcp, mockito, spring-jdbc, jackson-databind). Other modules build on it.

Main entry point: `org.dragonrider.DragonRider`. Extension points: `ToggleDoctrine`/`RevolvingDoctrine`, `RelicVault`, `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`, `AuthorizationsManager`, `KeyValueDriver`, mappers.

No files here; code is under `org/dragonrider`. Resources (XSDs, SQL DDL) are in `../resources`.

## Subfolders

- [org/](org/CLAUDE.md) - grouping folder leading to `org/dragonrider`.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
