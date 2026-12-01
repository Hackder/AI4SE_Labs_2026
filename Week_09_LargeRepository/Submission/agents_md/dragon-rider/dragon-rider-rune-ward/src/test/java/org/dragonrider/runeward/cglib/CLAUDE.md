# src/test/java/org/dragonrider/runeward/cglib

Tests that rune-ward flipping still works when Spring uses CGLIB class proxies. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `AspectConfiguration` - `@Configuration` active only in profile `cglib`, with `@EnableAspectJAutoProxy(proxyTargetClass = true)`.
- `Aspect` - `@Aspect` component with an `@Around` advice on `execution(* org.dragonrider..*.*(..))` that just proceeds; forces proxying of the beans.
- `FeatureAdvisorCGLIBTest` - `@ActiveProfiles("cglib")` Spring JUnit4 test autowiring `DragonRider`, greeting, goodbye and whole-class beans; creates the `language-english` / `language-french` features before tests.
