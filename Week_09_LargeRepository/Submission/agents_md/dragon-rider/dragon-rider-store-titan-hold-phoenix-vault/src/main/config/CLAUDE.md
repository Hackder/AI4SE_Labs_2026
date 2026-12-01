# dragon-rider-store-titan-hold-phoenix-vault/src/main/config

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders. Not on the classpath; these are sample table definitions for creating the DynamoDB tables with the AWS CLI (the store classes' Javadoc refers to equivalent create-table JSON files).

- `create-feature-phoenix-vault-table.json` - table `dragonridergonriderfeatures`: hash key `featureUid` (S), global secondary index `dragonridergonriderfeaturesgroup` on `groupName` (projection ALL), PROVISIONED 4 RCU / 4 WCU.
- `create-property-phoenix-vault-table.json` - table `dragonridergonriderproperties`: hash key `name` (S), PROVISIONED 4 RCU / 4 WCU.

Note the table and index names differ from the code defaults in `PhoenixVaultConstants` (`dragonrider-features`, `dragonrider-properties`, `dragonrider-feature-groups`).
