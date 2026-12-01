# src/test/java/org/dragonrider/test/store/

Tests for the feature store (`RelicVault`) implementations: in-memory, JDBC (`RelicLedger`) and XML-loaded.

## Classes
- `CoreRelicVaultTestSupport` (abstract, implements `TestConstantsDragonRider`): shared contract test suite (read/readAll, null/empty ids, enable/disable, missing features, ...) that each store test subclasses by supplying its store in `setUp`.
- `InMemoryRelicVaultTest`: in-memory store; initialization variants, no import of empty/null/invalid, importing twice.
- `RelicLedgerCoreTest`, `RelicLedgerPrefixTest` (table-name prefix, `ddl-prefix-*.sql`), `RelicLedgerXmlTest`: JDBC store on HSQLDB, default tables, custom prefix and XML import; also groups and the query builder.
- `RelicLedgerSchemaTest`: DB-schema-qualified tables (`named-schema-ddl.sql`, `schemanamed-ff-store.sql`), schema creation, custom properties.
- `RelicLedgerTestInvalidData`: reads invalid stored data/strategy (`ff-invalidstore.sql`).
- `RelicLedgerErrorTest`: uses mocks to force `SQLException`s in every store operation and checks error handling.
- `JdbcFeatureDataSourceTest`: closing of statements, result sets and connections, rollback, DataSource use.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
