# dragon-rider-core/src/main/java/org/dragonrider/property/store

Package `org.dragonrider.property.store`: storage SPI and implementations for `Property` objects.

## Classes

- `PropertyStore` (interface) - exist/create/read (with default)/update/delete property, `readAllProperties`, `listPropertyNames`, `isEmpty`, `clear`, `importProperties`, `createSchema`.
- `AbstractPropertyStore` - shared logic: XML import (`importPropertiesFromXmlFile`), `updateProperty`, `readProperty` with default, `toJson`.
- `InMemoryPropertyStore` - default store backed by a `LinkedHashMap`; can be seeded from an XML file/stream or a map. Not synchronized.
- `EstateLedger` - JDBC store over a `DataSource` (optionally seeded from XML), creates its schema via `createSchema`.
- `JdbcPropertyMapper` - maps a `ResultSet` row to a `Property<?>`.

Wrapped by `PropertyStoreAuditProxy` and `DragonRiderCacheProxy`. Key-value variant: `KeyValuePropertyStore` in [store/kv](../../store/kv/CLAUDE.md).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
