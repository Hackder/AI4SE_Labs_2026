# dragon-rider-store-sorceress-chronicle/src/test/java/org/dragonrider/sorceresschronicle

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

All four test classes are annotated `@Ignore` and declare a static `SorceressChronicleConnection` with a method to start an embedded Cassandra (cassandra-unit):
- `RelicVaultSorceressChronicleTest`: extends core `RelicVaultTestSupport` for `RelicVaultSorceressChronicle`; adds `testCustoms`.
- `PropertyStoreSorceressChronicleTest`: extends `PropertyStoreTestSupport`; adds `testCustoms`.
- `EventRepositorySorceressChronicleTest`: extends `EventRepositoryTestSupport`; adds `testCustom`.
- `SorceressChronicleTest`: tests constants, mapper, query builder and connection behaviour (expects `NoHostAvailableException` for unreachable/unauthenticated hosts and `IllegalArgumentException` for bad host input).
