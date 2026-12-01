# dragon-rider-store-knot-weaver

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose
Maven module (jar) that stores dragon-rider flip state (features, groups, properties, toggle doctrines/strategies) in a **Neo4j graph database** (called "KnotWeaver" here), using the embedded `GraphDatabaseService` API and Cypher queries.

## Graph model
Node labels `DRAGONRIDER_FEATURE`, `DRAGONRIDER_FEATURE_GROUP`, `DRAGONRIDER_PROPERTY`, `DRAGONRIDER_FEATURE_PROPERTY`, `DRAGONRIDER_FLIPPING_STRATEGY`; relationships `MEMBER_OF` (feature to group), `PROPERTY_OF`, `STRATEGY_OF`. `README.md` documents sample Cypher for creating test data.

## Entry points
- `org.dragonrider.knotweaver.store.RelicVaultKnotWeaver` - feature store (extends `AbstractRelicVault`).
- `org.dragonrider.knotweaver.store.PropertyStoreKnotWeaver` - property store (extends `AbstractPropertyStore`).
Both are built with `new X(GraphDatabaseService)`; `RelicVaultKnotWeaver.createSchema()` creates the schema.

## Configuration
No config files in production. The caller supplies the `GraphDatabaseService`. pom property `version.knot-weaver` (from the parent) sets the Neo4j version; Java source/target 1.8; maven-failsafe-plugin is configured; extra Maven repositories point at `m2.knot-weaver.org`.

## Extension points
Subclass or replace the two stores; add queries to `DragonRiderKnotWeaverConstants`; adjust node conversion in `KnotWeaverMapper`.

## Sibling/module dependencies (pom.xml)
Compile: `dragon-rider-core`, `dragon-rider-utils-json` (both `${project.version}`, parent `dragon-rider-parent` 1.8.3), `org.neo4j:neo4j`. Test: `dragon-rider-test`, neo4j-io and neo4j-kernel test-jars, spring-test, hamcrest-all, junit, mockito-all, logback, jcl-over-slf4j.

## Contents
- `README.md` - sample Cypher queries.
- `pom.xml`
- [src/](src/CLAUDE.md) - `main/java` (mapper, store, constants) and `test` (embedded-Neo4j tests, fixtures).
