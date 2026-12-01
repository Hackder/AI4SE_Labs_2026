# src/main/java/org/dragonrider/spring/placeholder

Package `org.dragonrider.spring.placeholder`: substitution of DragonRider values into Spring bean definitions. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

## Key types

- `DragonRiderPropertiesPlaceHolderConfigurer` - `BeanFactoryPostProcessor` (Ordered, BeanNameAware, BeanFactoryAware) holding a `DragonRider`. Visits every bean definition except itself with the visitor below; failures become `BeanInitializationException`.
- `PropertiesPlaceHolderBeanDefinitionVisitor` - `BeanDefinitionVisitor` resolving `@dragonriderProperty{name}` (property value as string) and `@dragonriderFeature{name}` (feature enabled true/false) in string values. Detects circular references; throws `PropertyNotFoundException` / `FeatureNotFoundException` for unknown names. Requires a non-null `DragonRider`.
- `package-info.java` - package docs only.
