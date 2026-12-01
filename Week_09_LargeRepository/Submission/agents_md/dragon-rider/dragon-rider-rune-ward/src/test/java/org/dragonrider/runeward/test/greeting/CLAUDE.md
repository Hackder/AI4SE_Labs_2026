# src/test/java/org/dragonrider/runeward/test/greeting

Method-level flipping between English and French greetings. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `GreetingService` - interface: `sayHello` flips on `language-french` to bean `greeting.french`; `sayHelloWithClass` flips to `GreetingServiceFrenchImpl` by class.
- `GreetingServiceEnglishImpl` (`greeting.english`: "Hello"/"Hi") and `GreetingServiceFrenchImpl` (`greeting.french`: "Bonjour"/"Salut").
- `GreetingServiceTest` - Spring JUnit4 test: enabling `language-french` switches `sayHello` output from "Hello" to "Bonjour"; also tests the `context-french` feature through `ContextService` with a `ToggleContext` passed as parameter.
- `package-info.java` - package docs only.
