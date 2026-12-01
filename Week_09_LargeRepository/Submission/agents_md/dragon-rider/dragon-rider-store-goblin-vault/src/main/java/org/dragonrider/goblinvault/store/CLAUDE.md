# dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Store implementations on top of HBase client API (Get/Put/Scan on `Table`), each holding a `GoblinVaultConnection` (no-arg and connection constructors) and a static mapper from `../mapper/`. IOExceptions are wrapped in the core access exceptions.

- `RelicVaultGoblinVault` (extends `AbstractRelicVault`): feature store on table `dragonrider_features`. `createSchema()` creates it with column families `f` and `p`; implements `exist`, `create`, `enable`, etc. using `GoblinVaultFeatureMapper`.
- `PropertyStoreGoblinVault` (extends `AbstractPropertyStore`): property store on `dragonrider_properties` (family `p`); `createSchema`, `existProperty`, `createProperty`, `readProperty`, `deleteProperty` via `GoblinVaultPropertyMapper`; throws `PropertyAccessException` on IO errors.
- `EventRepositoryGoblinVault` (extends `AbstractEventRepository`): audit/event repository on table `dragonrider_audit`; writes events via `Put`, and builds `Scan`s with `SingleColumnValueFilter`s on the event timestamp (from/to) plus other filters; throws `AuditAccessException`.

No subfolders.
