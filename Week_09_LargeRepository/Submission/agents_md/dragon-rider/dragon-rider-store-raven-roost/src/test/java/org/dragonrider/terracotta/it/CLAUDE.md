# dragon-rider-store-raven-roost/src/test/java/org/dragonrider/terracotta/it

Parent: [../CLAUDE.md](../CLAUDE.md)

Integration test folder. Leaf.

- `RelicVaultTerracottaTestIT` - extends `RelicVaultTestSupport`; builds a `RelicVaultRavenRoost` from an Ehcache `Configuration` pointing at a Terracotta server (`localhost:9510`, 128 MB local heap for the default and features caches), imports `dragonrider.xml`, and deletes all features after each test. The class is annotated `@Ignore`, so it does not run. The pom starts a Terracotta server (tc-maven-plugin, config `tc-config.xml`) around the failsafe integration-test phase.
