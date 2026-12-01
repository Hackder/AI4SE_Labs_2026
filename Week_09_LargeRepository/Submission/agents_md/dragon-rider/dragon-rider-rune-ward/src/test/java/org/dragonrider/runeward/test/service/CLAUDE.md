# src/test/java/org/dragonrider/runeward/test/service

Type-level `@Flip` on stereotype-annotated beans (`@Service`, `@Repository`). Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `FlippingServiceStereotype` / `FlippingRepositoryStereotype` - interfaces annotated `@Flip(name="language-french", alterBean=...)` (`whole.french.service` / `whole.french.repo`).
- `FlippingServiceEnglish` (`whole.english.service`), `FlippingServiceFrench` (`whole.french.service`), `FlippingRepositoryEnglish` (`whole.english.repo`), `FlippingRepositoryFrench` (`whole.french.repo`) - "Hello"/"Big Ben" vs "Francais"/"Tour eiffel".
- `FlippingServiceTest`, `FlippingRepositoryTest` - Spring JUnit4 tests: default English results; after enabling `language-french`, French results; feature disabled afterwards.
- `package-info.java` - package docs only.
