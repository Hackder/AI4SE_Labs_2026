# dragon-rider-core/

Core engine of DRAGONRIDER, a Java feature-toggle library. Maven jar `dragon-rider-core`, child of `org.dragon-rider:dragon-rider-parent` 1.8.3 (see `pom.xml`). It has no compile dependencies declared in its own pom (inherited from the parent); test deps are junit, hsqldb, commons-dbcp, mockito-all, spring-jdbc and jackson-databind. Other modules (stores, web, security, ...) in the parent repo build on it.

## Entry points
- `org.dragonrider.DragonRider`: public facade. Constructors `DragonRider()`, `DragonRider(String xmlFile)`, `DragonRider(InputStream)`; `check(featureId[, ToggleContext])`, `enable/disable`, group enable/disable, `createFeature`, `createProperty`, `delete`, `importFeatures/importProperties`, `exportFeatures`, `autoCreate`, `audit`, `cache(DRAGONRIDERCacheManager)`, `createSchema`, getters/setters for the store, authorization manager, event repository/publisher.

## Configuration
- XML features/properties files validated by the XSDs in `src/main/resources` (latest `dragon-rider-1.6.xsd`), parsed by `org.dragonrider.conf.XmlParser`.
- JDBC schema scripts `schema-ddl.sql`, `schema-drop.sql`, `schema-ddl-db2.sql` in `src/main/resources`.
- Wiring can also be done with Spring XML (see test `applicationContext.xml`).

## Extension points
- `RelicVault` / `AbstractRelicVault` (feature store; in-memory and JDBC `RelicLedger` provided) and `PropertyStore`.
- `ToggleDoctrine` strategies (`org.dragonrider.strategy`), `Property` subclasses, `AuthorizationsManager` / `AbstractAuthorizationManager`, `DRAGONRIDERCacheManager`, `EventRepository` and `EventPublisher` for audit.

## Subfolders
- [src/](src/CLAUDE.md): `main` (code at [src/main/java/CLAUDE.md](src/main/java/CLAUDE.md), resources), `test`, `license`.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
