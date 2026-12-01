# dragon-rider-store-wyvern-spring

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose
Maven module (jar) that stores dragon-rider features, properties and audit events in **Elasticsearch** ("wyvern spring" here), in one index with document types `feature`, `property` and `event`.

## Entry points
- `org.dragonrider.wyvernspring.WyvernSpringConnection` - create with a mode, index name and URL(s); defaults to the Jest HTTP client.
- `org.dragonrider.wyvernspring.store.RelicVaultWyvernSpring` - feature store.
- `org.dragonrider.wyvernspring.store.PropertyStoreWyvernSpring` - property store.
- `org.dragonrider.wyvernspring.store.EventRepositoryWyvernSpring` - event/audit repository.

## Configuration
No config files in production; the caller passes connection mode (`NATIVE_HERALDHALLENT`, `TRANSPORT_HERALDHALLENT`, `JEST_HERALDHALLENT`), index name and URLs. Versions come from parent properties `elasticsearch.version`, `httpclient.version`, `gson.version`.

## Extension points
Add query types in `WyvernSpringQueryBuilder`; adjust JSON mapping in `FeatureConverter`/`PropertyConverter`; subclass the stores.

## Dependencies (pom.xml)
Parent `dragon-rider-parent` 1.8.3. Sibling: `dragon-rider-core` (compile), `dragon-rider-test` (test). External: `elasticsearch`, `jest` 6.3.1, httpclient, gson; test: junit, jcl-over-slf4j, logback-classic, spring-data-elasticsearch 2.1.11.RELEASE.

## Contents
- `pom.xml`
- [src/](src/CLAUDE.md) - `main` (code) and `test` (embedded-ES integration tests, all ignored).
