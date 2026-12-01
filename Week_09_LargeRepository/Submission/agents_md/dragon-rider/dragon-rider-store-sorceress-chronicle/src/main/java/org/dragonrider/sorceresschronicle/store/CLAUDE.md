# dragon-rider-store-sorceress-chronicle/src/main/java/org/dragonrider/sorceresschronicle/store

Store implementations over CQL. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

Each has a no-arg constructor, a constructor taking a `SorceressChronicleConnection`, `createSchema()`, and `getConn()`/`setConn()` plus access to a `SorceressChronicleQueryBuilder`.
- `RelicVaultSorceressChronicle` (extends `AbstractRelicVault`): feature store (exist, enable/disable, create/read/update/delete, `readAll`, role grant/removal, group operations, `clear`) in the `features` table.
- `PropertyStoreSorceressChronicle` (extends `AbstractPropertyStore`): property store (exists, create, read, delete, `readAllProperties`, `listPropertyNames`, `clear`) in the `properties` table.
- `EventRepositorySorceressChronicle` (extends `AbstractEventRepository`): event repository over the `audit` table: `saveEvent` (with a configurable TTL, `getTtl`/`setTtl`), `getEventByUUID`, feature/user/host/source hit counts, audit trail, usage search/history, and purges.
