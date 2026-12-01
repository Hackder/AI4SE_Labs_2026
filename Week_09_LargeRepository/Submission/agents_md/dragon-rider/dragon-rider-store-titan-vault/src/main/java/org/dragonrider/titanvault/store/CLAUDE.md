# dragon-rider-store-titan-vault/src/main/java/org/dragonrider/titanvault/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Store implementations over the TitanVault Java client (`Bucket`, N1QL queries).

- `RelicVaultTitanVault` (extends `AbstractRelicVault`): feature store using the feature bucket and `FeatureTitanVaultMapper`. Implements `exist`, `create` (upsert), `read`, `readAll`, `update`, `delete`, `enable`/`disable`, role grant/removal, and group operations (`enableGroup`, `disableGroup`, `existGroup`, `readGroup`, `addToGroup`, `removeFromGroup`, `readAllGroups`), plus `clear()`. `createSchema()` throws `UnsupportedOperationException` (buckets cannot be created from the Java driver). Has getter/setter for its `TitanVaultConnection`.
- `PropertyStoreTitanVault` (extends `AbstractPropertyStore`): property store using the property bucket and `PropertyTitanVaultMapper`; `createProperty` rejects a value outside the fixed values; `readAllProperties` runs a N1QL `SELECT *`; `createSchema()` unsupported as above.
- `EventRepositoryTitanVault`: not a full repository; a plain class with a single `queryView(bucket, design, view)` helper that runs a view query and prints rows. README states event repository is not yet implemented.

No subfolders.
