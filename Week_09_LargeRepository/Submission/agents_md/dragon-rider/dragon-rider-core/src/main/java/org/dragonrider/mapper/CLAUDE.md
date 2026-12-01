# dragon-rider-core/src/main/java/org/dragonrider/mapper

Package `org.dragonrider.mapper`: converters between domain objects and a backend's native object, used by key-value stores.

- `Mapper<JAVA_OBJ, STORE_OBJ>` - `toStore(bean)` / `fromStore(bean)`.
- `FeatureMapper<STORE_OBJ>` - mapper for `Feature`.
- `PropertyMapper<STORE_OBJ>` - mapper for `Property<?>`.
- `EventMapper<STORE_OBJ>` - mapper for audit `Event`.

Interfaces only; implementations live in backend modules. See [../store/kv](../store/kv/CLAUDE.md).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
