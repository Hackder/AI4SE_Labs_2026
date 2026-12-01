# dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.store`: the persistent stores on the Jedis connection from [../phoenixnest/](../phoenixnest/CLAUDE.md). Each takes a `PhoenixNestConnection` or host/port (and optional password) and exposes `getJedis()`. Leaf folder.

## Classes

- `RelicVaultPhoenixNest` - extends `AbstractRelicVault`: feature CRUD (`exist`, `read`, `create`, `update`, `delete`, `enable`/`disable`, `readAll`), roles (`grantRoleOnFeature`, `removeRoleFromFeature`), groups (`readGroup`, `existGroup`, `enableGroup`, `disableGroup`, `addToGroup`, `removeFromGroup`, `readAllGroups`) and `clear`. Constructors also accept an XML features file to import.
- `PropertyStorePhoenixNest` - extends `AbstractPropertyStore`: `existProperty`, `createProperty`, `readProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, `clear`; optional XML import file in constructors.
- `EventRepositoryPhoenixNest` - extends `AbstractEventRepository`: saves audit/usage events (Jackson serialisation, date-based keys `yyyyMMdd`, `UPPER_LIMIT` of 50000), event lookup, hit counts per feature/host/user/source, usage history, event search, audit trail, purges.
