# dragon-rider-store-willow-ledger/src/test/java/org/dragonrider/test/store

Parent: [../CLAUDE.md](../CLAUDE.md)

JUnit tests for the JDBC stores in `org.dragonrider.willowledger.store`, run against an embedded HSQL database (`EmbeddedDatabaseBuilder`, scripts loaded from the classpath). Leaf folder. The relic-vault, property-store and event-repository tests inherit their test cases from the `RelicVaultTestSupport`, `PropertyStoreTestSupport` and `EventRepositoryTestSupport` base classes (from the `dragon-rider-test` dependency); each subclass only supplies the store under test and the database setup/teardown.

## Tests

- `WillowLedgerRelicVaultTest`, `WillowLedgerEmbedDataSourceStoreTest`, `WillowLedgerRelicVaultTestInitXml` - `TreasuryLedger` on HSQL loaded with `schema-ddl.sql` and `ff-store.sql`.
- `WillowLedgerRelicVaultPrefixTest` - `TreasuryLedger` with `JdbcQueryBuilder("T_DRAGONRIDER_", "_01")`, using `ddl-prefix-schema.sql` and `ddl-prefix-data.sql`.
- `WillowLedgerXMLDataSourceStoreTest` - Spring runner (`applicationContext-jdbc-test.xml`) with an autowired `RelicVault`; overrides a few cases (e.g. group listing, missing-feature errors).
- `WillowLedgerPropertyStoreTest` - `CustodyLedger` on the standard scripts.
- `WillowLedgerPropertyStorePrefixTest` - `CustodyLedger` with the prefixed/suffixed table names.
- `WillowLedgerEventRepositoryTest` - `AuditLedger` on the standard scripts.
- `WillowLedgerStoresCreateSchema` - creates schemas `DRAGONRIDER` and `DRAGONRIDER_2` in an empty HSQL DB and checks `createSchema()` creates the feature, role and custom-property tables.
- `TestWillowLedgerErrors` - `getJdbcTemplate()` without a data source throws `IllegalStateException` for `TreasuryLedger` and `CustodyLedger`.

Resources used: [../../../../../resources/](../../../../../resources/CLAUDE.md).
