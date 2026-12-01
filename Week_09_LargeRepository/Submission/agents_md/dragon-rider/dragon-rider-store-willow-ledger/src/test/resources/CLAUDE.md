# dragon-rider-store-willow-ledger/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Test fixtures for the HSQL-backed tests in [../java/org/dragonrider/test/store/](../java/org/dragonrider/test/store/CLAUDE.md). Leaf folder. Note: the tests also load `schema-ddl.sql` from the classpath; that file is not in this folder.

- `applicationContext-jdbc-test.xml` - Spring context: a `TreasuryLedger` bean (`dbStore`) wired to an embedded HSQL `ff.jdbc.datasource` initialised by `schema-ddl.sql` and `ff-store.sql`, plus a `DataSourceTransactionManager` and `tx:annotation-driven`. Used by `WillowLedgerXMLDataSourceStoreTest`.
- `ff-store.sql` - sample data inserted into `DRAGONRIDER_FEATURES`, `DRAGONRIDER_ROLES`, `DRAGONRIDER_PROPERTIES`, `DRAGONRIDER_CUSTOM_PROPERTIES` (features such as `first`, `second`, `third`, `forth`, `AwesomeFeature`). Used by most tests.
- `schemanamed-ff-store.sql` - same data, but with table names qualified by the `DRAGONRIDER.` schema. Not referenced by any test I read.
- `ddl-prefix-schema.sql` - creates `T_DRAGONRIDER_FEATURES_01`, `_ROLES_01`, `_CUSTOM_PROPERTIES_01`, `_PROPERTIES_01`, `_AUDIT_01`. Used by the `*PrefixTest` classes.
- `ddl-prefix-data.sql` - sample data for those prefixed tables (same pattern as `ff-store.sql`). Used by the `*PrefixTest` classes.
