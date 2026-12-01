# dragon-rider-store-spring-sky-charter/src/main/java/org/dragonrider/spring/skycharter/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder.

- `DragonRiderPropertyStoreSpringConfig`: extends `AbstractPropertyStore`; a read-only property store over a Spring `PropertySource<Property<?>>`. Implements `existProperty`, `readProperty`, `readAllProperties`, `listPropertyNames` (only returns names if the source is an `EnumerablePropertySource`, via an `isAssignableFrom` check). `clear`, `createProperty`, `deleteProperty` throw `UnsupportedOperationException`.
- `DragonRiderEnvironmentRepository`: implements Spring Cloud Config Server's `EnvironmentRepository`; `findOne` is an unimplemented stub (TODO) returning null.
