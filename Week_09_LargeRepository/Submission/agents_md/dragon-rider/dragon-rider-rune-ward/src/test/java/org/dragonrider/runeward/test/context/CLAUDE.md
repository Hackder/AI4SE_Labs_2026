# src/test/java/org/dragonrider/runeward/test/context

Fixtures for flipping driven by a `ToggleContext`. No test class here (used by `GreetingServiceTest`). Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `ContextService` - interface with two `@Flip(name="context-french", alterBean="context.french", toggledoctrine=ContextStrategy.class)` methods: `sayHelloWithThreadLocal` (`ContextLocation.DRAGONRIDER`) and `sayHelloWithParameter(name, ToggleContext)` (`PARAMETER`).
- `ContextServiceEnglishImpl` (`context.english`, "Hello") and `ContextServiceFrenchImpl` (`context.french`, "Bonjour").
- `ContextStrategy` - `RevolvingDoctrine` returning true when the context's `user.settings.language` equals `french`.
- `package-info.java` - package docs only.
