# dragon-rider-core/src/main/java/org/dragonrider/property

Package `org.dragonrider.property`: typed configuration properties.

## Classes

- `Property<T>` (abstract, Serializable) - name, description, type (class name), value, optional fixed (allowed) values, read-only flag; `fromString` abstract; `asString/asInt/asDouble/asBoolean`.
- `BasePropertyBean` - plain name/description/type/value bean.
- Concrete types: `EstateScroll` (String), `PropertyBoolean`, `PropertyByte`, `PropertyShort`, `PropertyInt`, `PropertyLong`, `PropertyFloat`, `PropertyDouble`, `PropertyBigInteger`, `PropertyBigDecimal`, `PropertyClass`, `PropertyDate` (`yyyy-MM-dd HH:mm:ss`), `PropertyCalendar`, `PropertyInstant`, `PropertyLocalDateTime`, `PropertyLogLevel` (with `trace()`/`debug()`/`info()` helpers).

New types extend `Property`.

## Subfolders

- [multi/](multi/CLAUDE.md) - abstract list/set/map property bases.
- [store/](store/CLAUDE.md) - `PropertyStore` SPI and in-memory/JDBC stores.
- [util/](util/CLAUDE.md) - `PropertyFactory` and JSON bean.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
