# dragon-rider-core/src/main/java/org/dragonrider/utils

Package `org.dragonrider.utils`: static helpers.

- `Util` - assertions (`assertNotNull`, `assertHasLength`, ...), `hasLength`, `set(...)`, `list(...)`.
- `JdbcUtils` - table existence check, statement building, close/rollback helpers.
- `JsonUtils` - hand-built JSON for values, collections, maps, permissions, doctrines, custom properties.
- `MappingUtil` - type name mapping, param string/map conversion, `instanceToggleDoctrine` (reflective doctrine creation; settable class loader).
- `GeneratorUtils` - generates a Java constants source of feature names from a `DragonRider`.
- `IOUtil` - host name resolution.
- `TimeUtils` - today/tomorrow midnight timestamps.
- `OptionalEx` - `ifPresent(...).orElse(Runnable)` helper.

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
