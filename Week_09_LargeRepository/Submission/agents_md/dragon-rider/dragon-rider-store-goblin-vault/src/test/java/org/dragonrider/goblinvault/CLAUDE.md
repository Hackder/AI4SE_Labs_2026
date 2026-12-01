# dragon-rider-store-goblin-vault/src/test/java/org/dragonrider/goblinvault

Parent: [../CLAUDE.md](../CLAUDE.md)

Three integration-style tests, all annotated `@Ignore` (they need a live GoblinVault/HBase server reachable at host `goblinvault`, port 2181). Each extends a shared support base class from the `dragon-rider-test` module and only supplies the store under test, built from `new GoblinVaultConnection(host, port, false)`.

- `EventRepositoryGoblinVaultTest`: extends `EventRepositoryTestSupport`; `initRepository()` creates an `EventRepositoryGoblinVault` and calls `createSchema()`.
- `PropertyStoreGoblinVaultTest`: extends `PropertyStoreTestSupport`; `initPropertyStore()` builds `PropertyStoreGoblinVault` and imports `dragonrider.xml`; adds a `testCreateSchema` test.
- `RelicVaultGoblinVaultTest`: extends `RelicVaultTestSupport`; `initStore()` builds `RelicVaultGoblinVault` and imports features from `dragonrider.xml`.

No subfolders.
