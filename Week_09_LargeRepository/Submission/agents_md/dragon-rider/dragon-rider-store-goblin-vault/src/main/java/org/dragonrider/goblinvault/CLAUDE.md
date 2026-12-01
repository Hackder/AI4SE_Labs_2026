# dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.goblinvault`: connection handling and constants for the HBase-backed store.

- `GoblinVaultConnection`: wraps a Hadoop/HBase `Configuration`. Constructors: default (localhost:2181), `(xmlConf, checkConfig)` loading an XML resource, `(checkConfig)`, `(zooKeeperQuorum, port, checkConfig)`, and `(Configuration, checkConfig)`. Methods: `checkGoblinVaultConfiguration()` (throws if server unreachable), `createTable(name, columnFamilies)` (only if absent), `truncateTable`, `listTablesName()`, `getConfig()`.
- `GoblinVaultConstants`: config keys/defaults (`goblinvault.zookeeper.quorum` default `localhost`, client port 2181, master/region/REST/Thrift ports), table names (`dragonrider_features`, `dragonrider_properties`, `dragonrider_audit`), column family names (features: `f` core and `p` properties), column names and their byte[] forms.

Subfolders:
- [mapper/](mapper/CLAUDE.md): domain object <-> HBase Put/Result mappers.
- [store/](store/CLAUDE.md): feature, property and event store implementations.
