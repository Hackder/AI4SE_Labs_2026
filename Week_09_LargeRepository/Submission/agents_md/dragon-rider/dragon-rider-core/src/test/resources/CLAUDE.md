# src/test/resources/

Test fixtures on the test classpath.

## Configuration
- `logback.xml`: logging config for tests.
- `applicationContext.xml`: Spring bean definitions wiring store, cache manager, cache proxy, `DragonRider` and an authorization manager (Spring IoC init tests).
- `dragon-rider.xml`: default feature file (`AwesomeFeature`, `first` with security, ...) validated against `dragon-rider-1.4.0.xsd`.

## Parser fixtures (used by `test/parser`, `test/store`, `test/property`)
- `dragon-rider-parser-all.xml`, `-features.xml`, `-properties.xml`: full, features-only, properties-only documents.
- `test-featureXmlParserTest-ok.xml`, `-ko-enablerequired.xml`, `-ko-uidrequired.xml`, `-import-export.xml`.
- `test-feature-ko1..7.xml`: invalid feature definitions.
- `test-property1..5.xml`: property definitions (valid and invalid cases).

## Strategy fixtures (used by `test/strategy`)
- `test-clientFilterStrategy.xml`, `test-serverFilterStrategy.xml`, `test-strategy-officehour.xml`, `test-releaseDateStrategyTest-ok.xml`, `test-ponderationStrategy-ok.xml` / `-ko.xml`, `test-expressionFlipStategy-ok.xml`.

## SQL (HSQLDB, loaded via `SqlScriptRunner`)
- `ff-store.sql`: data inserts for features, roles, custom properties; `ff-invalidstore.sql`: invalid data variant.
- `named-schema-ddl.sql` + `schemanamed-ff-store.sql`: tables and data under a `DRAGONRIDER` schema.
- `ddl-prefix-schema.sql` + `ddl-prefix-data.sql`: tables with `T_..._01` prefixed names.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
- Main schemas: [../../main/resources/CLAUDE.md](../../main/resources/CLAUDE.md)
