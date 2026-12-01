# dragon-rider-store-knot-weaver/src/test/java/org/dragonrider/knotweaver

Tests for the Neo4j-backed store. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

Most tests start an impermanent embedded Neo4j (`TestGraphDatabaseFactory().newImpermanentDatabaseBuilder()`, with string/array block size 300) in `@BeforeClass`, create uniqueness constraints on feature `uid` and group `name`, and load sample data via Cypher.

- `KnotWeaverMapperTest` - plain unit test with Mockito `Node`s: private constructor instantiable, `fromNode2Property` throws `IllegalArgumentException` when `name` or `value` is missing, relationship enum has `MEMBER_OF`.
- `RelicVaultKnotWeaverTest` - extends `RelicVaultTestSupport` (from `dragon-rider-test`) to run the shared feature-store contract against `RelicVaultKnotWeaver`.
- `RelicVaultKnotWeaverLimitTest` - edge cases: default init, deleting the last element, changing group, removing from an invalid group (expects `GroupNotFoundException`).
- `RelicVaultKnotWeaverSchemaTest` - calls `createSchema()` twice and expects no error.
- `PropertyStoreKnotWeaverTest` - extends `PropertyStoreTestSupport` to run the shared property-store contract against `PropertyStoreKnotWeaver`, plus a default-init test.
