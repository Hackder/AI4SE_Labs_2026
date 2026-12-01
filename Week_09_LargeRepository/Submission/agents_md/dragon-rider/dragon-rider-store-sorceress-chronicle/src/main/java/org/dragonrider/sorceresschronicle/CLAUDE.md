# dragon-rider-store-sorceress-chronicle/src/main/java/org/dragonrider/sorceresschronicle

Package `org.dragonrider.sorceresschronicle`. Parent: [../CLAUDE.md](../CLAUDE.md).

Subfolders:
- [store/](store/CLAUDE.md): `RelicVaultSorceressChronicle`, `PropertyStoreSorceressChronicle`, `EventRepositorySorceressChronicle`.

Classes here:
- `SorceressChronicleConnection`: holds the DataStax `Cluster`/`Session`. Constructors: default, user/password, host/port, host/port/user/password, or an existing `Cluster`. `initSession()`, `createKeySpace()` (also with name and replication factor), `dropSchema()`, `isColumnFamilyExist(...)`, `close()`, plus getters/setters for keyspace, replication factor, host, port, credentials.
- `SorceressChronicleConstants`: defaults (keyspace `dragonrider`, host `127.0.0.1`, replication factor 3, CQL native port 9042 and other ports), admin login, table names `audit`, `features`, `properties`, column names for each table, and the `CREATE KEYSPACE` template.
- `SorceressChronicleQueryBuilder`: builds the CQL strings (drop/create tables, feature, role, group, property and audit queries, hit-count/audit-trail/usage queries from an `EventQueryDefinition`, truncates) for a given connection's keyspace.
- `SorceressChronicleMapper`: static converters from a driver `Row` to `Feature`, feature permissions, `Property` and `Event`.
