# src/test/java/org/dragonrider/runeward/test/noannotation

Flipping with beans declared in XML rather than by component scan (no stereotype annotations on the implementations). Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `GreetingService2` - interface with `@Flip` methods: `sayHello` (`language-french`, alterBean `greeting.noannotation.french`), `sayHelloWithClass` (alterClazz `GreetingServiceFrenchImpl2`), `sayHallow` (`language-german`, alterClazz `GreetingServiceGermanImpl`).
- `GreetingServiceEnglishImpl2`, `GreetingServiceFrenchImpl2`, `GreetingServiceGermanImpl` - the implementations (English one also has a `@Flip`-annotated `sayGerman`).
- `RuneWardWithoutAnnotationTest` - Spring JUnit4 test using `applicationContext-no-annotation.xml`; toggles `language-french` and asserts "Hello" vs "Bonjour", and the alter-class results ("Hi" vs "Salut").
