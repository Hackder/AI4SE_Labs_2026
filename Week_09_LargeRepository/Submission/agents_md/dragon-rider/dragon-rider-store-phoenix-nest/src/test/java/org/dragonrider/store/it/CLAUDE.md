# dragon-rider-store-phoenix-nest/src/test/java/org/dragonrider/store/it

Parent: [../CLAUDE.md](../CLAUDE.md)

Integration tests for the stores; all are `@Ignore`d, so they do not currently run. Leaf folder.

- `RelicVaultPhoenixNestTestIT` - `RelicVaultTestSupport` over `RelicVaultPhoenixNest` importing `dragonrider.xml`; deletes all features and destroys the pool afterwards.
- `PropertyStorePhoenixNestTestIT` - `PropertyStoreTestSupport` over `PropertyStorePhoenixNest("test-dragonrider-features.xml")`; cleans properties and pool.
- `EventRepositoryTestIT` - empty placeholder class.
