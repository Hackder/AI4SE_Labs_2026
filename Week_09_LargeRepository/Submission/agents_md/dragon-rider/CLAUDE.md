# dragon-rider (repository root)

Maven multi-module build `org.dragon-rider:dragon-rider-parent` 1.8.3 ("Feature Flipping for Java", Apache 2). It implements the feature-toggle pattern: features can be enabled/disabled at runtime, restricted to roles/groups, and further gated by pluggable flipping strategies (toggle doctrines). Parent: [../CLAUDE.md](../CLAUDE.md).

## Layout
- `pom.xml` is the parent POM: lists all modules, shared dependency/plugin management and the license-plugin setup.
- Every `dragon-rider-*` folder is a Maven module with the standard `src/main` + `src/test` layout. Many names are project-specific aliases for well-known technologies (e.g. `ember-forge` = Ignite, `storm-forge` = Hazelcast, `council-seal` = Consul); each module's CLAUDE.md says what the backend really is.
- `src/` is not a module: it only holds shared build resources (license text/header).

## Modules
Engine and support
- [dragon-rider-core/](dragon-rider-core/CLAUDE.md) — the engine. `DragonRider` facade, feature/property model, store and cache SPIs, strategies, audit, XML (XSD) configuration, JDBC schema scripts. Everything else depends on it.
- [dragon-rider-test/](dragon-rider-test/CLAUDE.md) — shared abstract JUnit suites that store/cache/audit modules subclass to verify themselves.
- [dragon-rider-utils-json/](dragon-rider-utils-json/CLAUDE.md) — Jackson parsers and JSON-string mappers for features, properties and events.
- [dragon-rider-rune-ward/](dragon-rider-rune-ward/CLAUDE.md) — annotation-based flipping (`@Flip`, autowired features/properties) and Spring AOP integration.
- [dragon-rider-security-spring/](dragon-rider-security-spring/CLAUDE.md) — authorisation manager reading users/roles from Spring Security.
- [dragon-rider-strategy-oracle-brew/](dragon-rider-strategy-oracle-brew/CLAUDE.md) — Drools-rule based flipping strategy.

Tools, UI and APIs
- [dragon-rider-web/](dragon-rider-web/CLAUDE.md) — web console and servlet integration (filters, tag library, Thymeleaf views, static assets).
- [dragon-rider-webapi/](dragon-rider-webapi/CLAUDE.md) — JAX-RS REST API resources (Swagger-documented).
- [dragon-rider-webapi-gryphon-codex/](dragon-rider-webapi-gryphon-codex/CLAUDE.md) — Jersey 2 implementation of the REST API plus HTTP client stores.
- [dragon-rider-herald-hall/](dragon-rider-herald-hall/CLAUDE.md) — interactive ANSI command-line client.
- [dragon-rider-citadel-watch/](dragon-rider-citadel-watch/CLAUDE.md) — JMX MBean to inspect and toggle features.

Persistence and property backends (each plugs into `DragonRider` as feature store, property store and/or audit repository)
- [dragon-rider-store-willow-ledger/](dragon-rider-store-willow-ledger/CLAUDE.md) — relational DB over JDBC.
- [dragon-rider-store-shaman-scroll-v3/](dragon-rider-store-shaman-scroll-v3/CLAUDE.md) — MongoDB.
- [dragon-rider-store-sorceress-chronicle/](dragon-rider-store-sorceress-chronicle/CLAUDE.md) — Cassandra.
- [dragon-rider-store-dragon-hoard/](dragon-rider-store-dragon-hoard/CLAUDE.md) — CouchDB (Ektorp).
- [dragon-rider-store-titan-vault/](dragon-rider-store-titan-vault/CLAUDE.md) — Couchbase-style JSON buckets.
- [dragon-rider-store-goblin-vault/](dragon-rider-store-goblin-vault/CLAUDE.md) — HBase.
- [dragon-rider-store-knot-weaver/](dragon-rider-store-knot-weaver/CLAUDE.md) — Neo4j graph.
- [dragon-rider-store-wyvern-spring/](dragon-rider-store-wyvern-spring/CLAUDE.md) — Elasticsearch.
- [dragon-rider-store-phoenix-nest/](dragon-rider-store-phoenix-nest/CLAUDE.md) — Redis (Jedis), also a cache manager.
- [dragon-rider-store-titan-hold-phoenix-vault/](dragon-rider-store-titan-hold-phoenix-vault/CLAUDE.md) — Amazon DynamoDB.
- [dragon-rider-store-titan-hold-griffin-seal/](dragon-rider-store-titan-hold-griffin-seal/CLAUDE.md) — AWS SSM Parameter Store (properties).
- [dragon-rider-store-council-seal/](dragon-rider-store-council-seal/CLAUDE.md) — Consul key/value.
- [dragon-rider-store-raven-roost/](dragon-rider-store-raven-roost/CLAUDE.md) — Ehcache (optionally Terracotta).
- [dragon-rider-store-rune-coffer/](dragon-rider-store-rune-coffer/CLAUDE.md) — generic JSR-107 cache; base for the two modules below.
- [dragon-rider-store-ember-forge/](dragon-rider-store-ember-forge/CLAUDE.md) — Ignite grid on top of rune-coffer.
- [dragon-rider-store-storm-forge/](dragon-rider-store-storm-forge/CLAUDE.md) — Hazelcast grid on top of rune-coffer.
- [dragon-rider-store-guild-charter/](dragon-rider-store-guild-charter/CLAUDE.md) — Apache Commons Configuration adapter (properties only).
- [dragon-rider-store-ember-ledger/](dragon-rider-store-ember-ledger/CLAUDE.md) — Netflix Archaius integration.
- [dragon-rider-store-spring-sky-charter/](dragon-rider-store-spring-sky-charter/CLAUDE.md) — Spring Cloud Config property source.

## Shared build resources
- [src/](src/CLAUDE.md) — repository-level `license/` resources used by the license plugin.

See each module's `CLAUDE.md` for entry points, configuration and extension points.
