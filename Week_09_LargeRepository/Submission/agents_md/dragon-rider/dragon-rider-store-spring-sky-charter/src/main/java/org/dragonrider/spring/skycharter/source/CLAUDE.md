# dragon-rider-store-spring-sky-charter/src/main/java/org/dragonrider/spring/skycharter/source

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder (plus `package-info.java`): exposes DragonRider properties as a Spring Cloud property source.

- `DragonRiderBootstrapConfiguration`: `@Configuration` with a nested configuration, active unless `spring.cloud.custom.config.enabled` is false; injects the `DragonRider` bean and declares a `DragonRiderPropertySourceLocator` bean (also prints the DragonRider instance to stdout).
- `DragonRiderPropertySourceLocator`: implements `PropertySourceLocator`; `locate` returns a `DragonRiderPropertySource`.
- `DragonRiderPropertySource`: `EnumerablePropertySource` named `DRAGONRIDERSource`; property names come from `dragonrider.getPropertiesStore().listPropertyNames()`, and `getProperty(name)` returns the `Property` object (not its raw value), or null if absent.
