# src/main/java/org/dragonrider/spring/autowire

Package `org.dragonrider.spring.autowire`: field injection of DragonRider features and properties into Spring beans. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

## Key types

- `DRAGONRIDERFeature` - field/method/parameter annotation: `value` (feature name; defaults to the field name when empty) and `required` (default true).
- `DRAGONRIDERProperty` - same shape for properties: `value` (property name) and `required`.
- `AutowiredDRAGONRIDERBeanPostProcessor` - `BeanPostProcessor` bean `dragonrider.autowiringpostprocessor`. After initialization it walks all fields up the class hierarchy and injects values from the autowired `DragonRider`. Feature fields may be `Feature`, `Boolean` or `boolean` (else `IllegalArgumentException`); property fields may be the `Property` itself or its value type. Null beans are returned as null.
- `package-info.java` - package docs only.
