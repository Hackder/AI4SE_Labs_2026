# dragon-rider-core/src/main/java/org/dragonrider/property/multi

Package `org.dragonrider.property.multi`: abstract bases for multi-valued properties. All are abstract; concrete typed lists/sets/maps are expected to be subclassed elsewhere.

## Classes

- `AbstractPropertyMultiValued<T, C extends Collection<T>>` - extends `Property<C>` and implements `Collection<T>`; parses from a delimited string (`getListDelimiter()`).
- `AbstractPropertyList<T>` - list flavor (`List<T>`), constructors accept values varargs, list or string.
- `AbstractPropertySet<T>` - set flavor (`Set<T>`).
- `AbstractPropertyMap<T, M extends Map<String, ? extends T>>` - extends `Property<M>` and implements `Map<String, T>`.

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
