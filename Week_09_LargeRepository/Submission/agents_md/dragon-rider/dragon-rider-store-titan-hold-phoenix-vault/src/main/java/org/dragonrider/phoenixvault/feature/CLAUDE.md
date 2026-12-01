# dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault/feature

Package `org.dragonrider.phoenixvault.feature`. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

## Classes
- `RelicVaultPhoenixVault` (extends `AbstractRelicVault`) - feature store on DynamoDB. Constructors mirror the property store (no-arg default client with table `dragonrider-features`, or an `AmazonDynamoDB`, plus deprecated table-name variants); construction calls `createSchema()`. Implements exist, create, enable/disable, read, readAll, delete, update, clear, createSchema, group operations (existGroup, readGroup, readAllGroups, addToGroup, removeFromGroup, enableGroup, disableGroup) and role grant/remove. Logs create/enable/disable/delete via SLF4J.
- `FeaturePhoenixVaultClient` (public, extends `PhoenixVaultClient<Feature>`) - table access with hash key `featureUid`; scans for all features and groups, queries the group global secondary index (`dragonrider-feature-groups`, throws `GroupNotFoundException` if empty), `updateFeatureAvailability`, table creation.
- `FeaturePhoenixVaultMapper` (implements `FeatureMapper<Item>`) - Feature to/from `Item`: uid, enable, description, group, strategy as JSON (via `JsonUtils`/`FeatureJsonParser`), roles as string set (empty role removed), custom properties as map of JSON strings (via `PropertyJsonParser`).
