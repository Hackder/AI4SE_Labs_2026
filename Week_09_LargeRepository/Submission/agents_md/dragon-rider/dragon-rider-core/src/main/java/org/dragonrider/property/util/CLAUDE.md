# dragon-rider-core/src/main/java/org/dragonrider/property/util

Package `org.dragonrider.property.util`: helpers for creating and serializing properties.

## Classes

- `PropertyFactory` - static `createProperty(...)` overloads: from name+value object, name+type+string value, a `PropertyJsonBean`, or full details with fixed values; instantiates the right `Property` subclass by type name.
- `PropertyJsonBean` - serializable bean (extends `BasePropertyBean`) carrying fixed values; converts `Property` to JSON (`asJson`) and back (`asProperty`).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
