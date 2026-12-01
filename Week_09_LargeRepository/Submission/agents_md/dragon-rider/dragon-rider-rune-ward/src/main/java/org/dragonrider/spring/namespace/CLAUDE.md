# src/main/java/org/dragonrider/spring/namespace

Package `org.dragonrider.spring.namespace`: custom Spring XML namespace support. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

## Key types

- `DragonRiderNameSpaceHandler` - `NamespaceHandlerSupport`; registers parsers for the tags `dragonrider` (constant `TAG_DRAGONRIDER`) and `property-placeholder`. Wired up via `META-INF/spring.handlers` in [../../../../../resources/META-INF/CLAUDE.md](../../../../../resources/META-INF/CLAUDE.md).
- `DragonRiderBeanDefinitionParser` - builds a `DragonRider` bean definition from the tag's attributes (simple parser). If `fileName` is set, installs `InMemoryRelicVault` and `InMemoryPropertyStore` loaded from that file; if `authManager` is set, references that bean as `authorizationsManager`. `autocreate` is only logged here.
- `DRAGONRIDERPlaceHolderBeanDefinitionParser` - registers a `DragonRiderPropertiesPlaceHolderConfigurer` bean (id `dragonrider.placeholder`, order 2) referencing the bean named `dragonrider`.
- `DragonRiderNameSpaceConstants` - tag names, attribute names (`id`, `autocreate`, `fileName`, `authManager`, `storeProperty`, `storeFeature`, `auditRepository`) and bean ids.
- `package-info.java` - package docs only.
