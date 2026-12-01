# src/main/java/org/dragonrider/runeward

Package `org.dragonrider.runeward`: annotation-driven feature flipping ("rune ward") for Spring beans. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

## Key types

- `Flip` - runtime annotation (on methods or types, `@Inherited`). Attributes: `name` (feature id, required), `toggledoctrine` (optional strategy class overriding the stored one), `flippingInitParams`, `contextLocation`, `alterClazz`, `alterBean` (alternative implementation used when the feature is on).
- `ContextLocation` - enum `NONE`, `PARAMETER`, `DRAGONRIDER`: where `FeatureAdvisor` finds the `ToggleContext` (method parameter vs. the DragonRider's context).
- `FeatureAdvisor` - Spring bean `ff.advisor`, an AOP `MethodInterceptor`. Finds `@Flip` on the method, its declaring interface or the executed class; checks the feature through the autowired `DragonRider` (`check` / `checkOveridingStrategy`). If on, redirects the call to `alterBean` or `alterClazz`; if off and no alternative is declared, returns `null`; otherwise `mi.proceed()`.
- `FeatureAutoProxy` - Spring bean `ff.autoproxy`, extends `AbstractAutoProxyCreator`. Scans interfaces of each bean (skipping `java.*`, caching results) for `@Flip` on the type or its methods and proxies matching beans with `ff.advisor`.
- `package-info.java` - package docs only.
