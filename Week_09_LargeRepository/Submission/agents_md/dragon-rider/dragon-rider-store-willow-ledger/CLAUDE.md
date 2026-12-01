# dragon-rider-store-willow-ledger

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose

Maven module (`org.dragon-rider:dragon-rider-store-willow-ledger`, jar, parent `dragon-rider-parent` 1.8.3) that stores flip state in a relational database through JDBC (Spring `JdbcTemplate`). It stores features, roles, groups, properties and the audit/event trail.

## Entry points

In `org.dragonrider.willowledger.store`:
- `TreasuryLedger` - `RelicVault` (features, roles, groups).
- `CustodyLedger` - `PropertyStore`.
- `AuditLedger` - `EventRepository` (audit trail, usage hit counts).

## Configuration

- Inject a `DataSource` via constructor or `setDataSource` (a Spring bean using `p:dataSource-ref` works; see the test context).
- Table names come from a `JdbcQueryBuilder`; override with `setQueryBuilder(new JdbcQueryBuilder(prefix, suffix))`.
- `createSchema()` on each store creates the tables.
- `pom.xml` sets `license.licenseResolver` to `${project.baseUri}/../src/license`.

## Extension points

Stores extend `AbstractRelicVault`, `AbstractPropertyStore`, `AbstractEventRepository` from core; custom SQL naming goes through `JdbcQueryBuilder`; row mapping is in the `rowmapper` package.

## Sibling dependencies (pom.xml)

- `dragon-rider-core` (compile), plus `spring-jdbc` and `spring-context`.
- Test scope: `dragon-rider-test`, junit, jcl-over-slf4j, logback-classic, hsqldb, spring-test.

## Subfolders

- [src/](src/CLAUDE.md) - `main` (the three JDBC stores plus dto/rowmapper helpers) and `test` (HSQL tests, SQL and Spring fixtures).
