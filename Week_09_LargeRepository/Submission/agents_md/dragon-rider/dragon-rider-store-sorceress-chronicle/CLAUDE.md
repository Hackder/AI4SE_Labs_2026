# dragon-rider-store-sorceress-chronicle

Maven module (jar) that stores flip state (features, properties, audit events) in **Apache Cassandra** via CQL and the DataStax driver (tables `features`, `properties`, `audit`). Parent: [../CLAUDE.md](../CLAUDE.md) (Maven parent `org.dragon-rider:dragon-rider-parent`).

## Entry points
- `org.dragonrider.sorceresschronicle.store.RelicVaultSorceressChronicle`: feature store.
- `...store.PropertyStoreSorceressChronicle`: property store.
- `...store.EventRepositorySorceressChronicle`: event/audit repository (with TTL).

## Configuration
Create a `SorceressChronicleConnection` (host/port/credentials or an existing `Cluster`), call `initSession()`, then pass it to a store constructor; `createSchema()` creates tables. Defaults in `SorceressChronicleConstants` (keyspace `dragonrider`, host 127.0.0.1, replication factor 3, port 9042). Pom properties: `version.sorceress-chronicle-driver.version` 3.5.1, `version.sorceress-chronicle.unit` 3.0.0.1.

## Extension points
Stores extend core `AbstractRelicVault`, `AbstractPropertyStore`, `AbstractEventRepository`; CQL is centralised in `SorceressChronicleQueryBuilder` and row conversion in `SorceressChronicleMapper`.

## Dependencies (pom.xml)
- Sibling: `dragon-rider-core`, `dragon-rider-utils-json` (compile), `dragon-rider-test` (test).
- External: `com.datastax.cassandra:cassandra-driver-core`; test: junit, jcl-over-slf4j, logback-classic, `cassandra-unit`. A `cassandra-maven-plugin` 3.5 block sits at the end of the pom inside what appears to be a comment.

## Subfolders
- [src/](src/CLAUDE.md): main code, resources and tests.

Other files: `.toDelete` (empty marker file).
