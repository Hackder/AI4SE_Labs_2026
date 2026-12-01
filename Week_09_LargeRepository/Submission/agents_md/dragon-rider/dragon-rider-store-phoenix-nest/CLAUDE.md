# dragon-rider-store-phoenix-nest

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose

Maven module (`org.dragon-rider:dragon-rider-store-phoenix-nest`, jar, parent `dragon-rider-parent` 1.8.3) storing flip state (features, roles, groups, properties, audit events) in a Redis-style server through the Jedis client (`redis.clients:jedis` 3.2.0). It also provides a distributed cache manager on the same connection.

## Entry points

- `org.dragonrider.store.RelicVaultPhoenixNest`, `PropertyStorePhoenixNest`, `EventRepositoryPhoenixNest`.
- `org.dragonrider.cache.DragonRiderCacheManagerPhoenixNest`.
- `org.dragonrider.phoenixnest.PhoenixNestConnection` (Jedis pool) and `PhoenixNestContants` (key names).

## Configuration

Pass host/port (optional password, ssl) or a prepared `PhoenixNestConnection`/Jedis pool to the constructors; stores can import an XML features file at construction. Cache TTL via `setTimeToLive`. Build: `redis-maven-plugin` starts/stops a server around the integration-test phase (forked flag from property `phoenix-nest-forked`, set to true in this pom; plugin version from parent), failsafe runs the `*IT` tests, compiler set to Java 1.8.

## Extension points

Extend `AbstractRelicVault`, `AbstractPropertyStore`, `AbstractEventRepository`; implement `DRAGONRIDERCacheManager`; supply your own Jedis `Pool`.

## Sibling dependencies (pom.xml)

- `dragon-rider-core`, `dragon-rider-utils-json`, jedis, jansi 1.11.
- Test: `dragon-rider-test`, junit, jcl-over-slf4j, logback-classic.

## Subfolders

- [src/](src/CLAUDE.md) - `main` (stores, cache manager, connection) and `test` (ignored ITs, fixtures).
