# dragon-rider-store-guild-charter/src/test/java/org/dragonrider/commonsconf

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder; JUnit 4 tests for both directions of the Commons Configuration bridge. Nothing is `@Ignore`d at class level.

- `PropertyStoreGuildCharterTest`: extends the shared `PropertyStoreTestSupport`; the store under test is a `PropertyStoreGuildCharter` over a `PropertiesConfiguration("application.properties")`. Adds `initializationOK` / `initializationKO` (using the store before a configuration is set throws `IllegalStateException`), overrides `readOKFixed` and `updateOK` for string-only values, and `@Ignore`s `updateKOInvalidValue` (fixed values unsupported) and `updateOKProperties` (all properties are strings).
- `DragonCharterTest`: loads an `InMemoryPropertyStore("dragonrider-configuration.xml")` into a `DragonCharter` and exercises `subset`, `getProperties(prefix)` (null key gives empty), `containsKey`/`isEmpty` null handling, `addProperty`/`addPropertyDirect`, `setProperty` (valid int vs. `InvalidPropertyTypeException` for a non-numeric string), `clearProperty`, and the typed getters (BigInteger, BigDecimal, lists, etc.).
- `GuildCharterWithPropertyStoreTest`: puts a `DragonCharter` over `dragonrider-properties.xml` into a `CompositeConfiguration` and checks `getString("e")` is `hello` and the underlying property keeps its description `comment`.
