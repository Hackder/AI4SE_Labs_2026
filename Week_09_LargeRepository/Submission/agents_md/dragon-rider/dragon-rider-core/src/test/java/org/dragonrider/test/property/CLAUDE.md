# src/test/java/org/dragonrider/test/property/

Tests for properties (`org.dragonrider.property`) and the property stores.

## Classes
- `AbstractPropertyStoreJunitTest`: shared contract suite for a `PropertyStore` (empty store, exist, add OK/KO variants, types such as LogLevel and Date, ...). Subclassed by `InMemoryPropertiesStoreTest`, `EstateLedgerTest` (JDBC), `EstateLedgerPrefixTest` (table prefix) and audit's `PropertyStoreAuditProxyTest`.
- `InMemoryPropertiesStoreTest`: in-memory store incl. XML initialization, invalid files and getters.
- `EstateLedgerSchemaTest`: JDBC property store with schema creation.
- `EstateLedgerErrorTest`: mocks to force SQL errors in each operation.
- `PropertyTest`: typed property classes (int, double, boolean, BigDecimal, ...) valid and invalid values, `EstateScroll`.
- `PropertyFactoryTest`: property creation by factory.
- `MultiValuedPropertyTest`: multi-valued properties (set, list, map) and map error cases.
- `CardinalPoint`: fixture `Property<Point>` with `north/south/east/west` setters.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
