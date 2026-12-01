# dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault

Root package `org.dragonrider.phoenixvault`. Parent: [../CLAUDE.md](../CLAUDE.md).

## Subfolders
- [feature/](feature/CLAUDE.md) - feature store, client and mapper.
- [property/](property/CLAUDE.md) - property store, client and mapper.

## Classes in this package
- `PhoenixVaultClient<T>` - abstract base wrapping `AmazonDynamoDB`/`DynamoDB` and a `Table`. Holds key name, billing mode and RCU/WCU. On construction it loads the optional classpath file named by `CONFIG_FILE`. Provides `deleteItem`, `getItem` (throws the subclass's not-found exception), `tableExists`, `deleteTable`; subclasses implement `createTable`, `get`, `put`, `getAll`, `loadProperties`, `notFoundException`.
- `PhoenixVaultConstants` - interface with config keys (`dragonrider.store.phoenixvault.{feature,property}.table.*`), config file name `dragonrider-phoenixvault.properties`, defaults (RCU/WCU 5), default table names (`dragonrider-features`, `dragonrider-properties`), group index name and attribute names.
