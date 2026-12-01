# dragon-rider-store-wyvern-spring/src/test/java/org/dragonrider/wyvernspring/store

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

Three integration tests, each starting an embedded local Elasticsearch node via `EmbeddedWyvernSpringServer` (data in a JUnit `TemporaryFolder`) and connecting with a Jest-mode `WyvernSpringConnection` to `http://localhost:9200`, index `dragonrider`. All three classes are annotated `@Ignore`.

- `RelicVaultWyvernSpringTest` - extends `RelicVaultTestSupport`; tests `RelicVaultWyvernSpring` (enablePause overridden to 2).
- `PropertyStoreWyvernSpringTest` - extends `PropertyStoreTestSupport`; tests `PropertyStoreWyvernSpring` (overrides `readAllProperties` as ignored).
- `EventRepositoryWyvernSpringTest` - extends `EventRepositoryTestSupport`; tests `EventRepositoryWyvernSpring` after `createSchema()` (one test, `testSaveEventUnit`, overridden as ignored).
