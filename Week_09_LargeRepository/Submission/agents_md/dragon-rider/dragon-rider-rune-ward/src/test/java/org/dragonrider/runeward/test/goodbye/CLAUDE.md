# src/test/java/org/dragonrider/runeward/test/goodbye

Fixtures for flipping with exceptions. No test class here (used by `FeatureAdvisorTest` and the CGLIB test). Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `GoodbyeService` - interface; methods flip on `language-english` via `alterBean="goodbye.english"` or `alterClazz=GoodbyeServiceEnglishImpl.class`, including variants that throw and ones declaring `InvocationTargetException`.
- `GoodbyeServiceEnglishImpl` (`goodbye.english`, "Goodbye"/"See you") and `GoodbyeServiceFrenchImpl` (`goodbye.french`, "Au revoir"/"A plus"); the exception methods throw `ApplicationException` or `InvocationTargetException(null)`.
- `package-info.java` - package docs only.
