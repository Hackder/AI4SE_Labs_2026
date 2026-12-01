# dragon-rider-store-titan-hold-phoenix-vault/src/test/java/org/dragonrider/phoenixvault/feature

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `RelicVaultPhoenixVaultIT` - integration test extending `RelicVaultTestSupport`, run against LocalStack DynamoDB (`localhost:4569`). Before each store init it clears data and imports `test-dragonrider-features.xml`. Adds two tests: granting a role to a feature without roles, and that adding an empty-string role is dropped on update. Currently annotated `@Ignore`.
