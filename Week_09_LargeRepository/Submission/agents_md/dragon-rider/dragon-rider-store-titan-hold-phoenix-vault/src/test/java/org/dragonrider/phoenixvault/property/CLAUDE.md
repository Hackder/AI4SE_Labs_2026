# dragon-rider-store-titan-hold-phoenix-vault/src/test/java/org/dragonrider/phoenixvault/property

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `PropertyStorePhoenixVaultIT` - integration test extending `PropertyStoreTestSupport`; runs with `LocalstackDockerTestRunner` (DynamoDB emulated by LocalStack at `http://localhost:4569`, region eu-central-1), builds a `PropertyStorePhoenixVault` and imports `test-dragonrider-features.xml`. Currently annotated `@Ignore`.
