# dragon-rider-store-knot-weaver/src/main/java/org/dragonrider/knotweaver/store

Package `org.dragonrider.knotweaver.store`. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

## Classes
- `RelicVaultKnotWeaver` (extends `AbstractRelicVault`) - the feature store on an embedded Neo4j `GraphDatabaseService` (passed to the constructor or set with `setGraphDb`). Runs Cypher from `DragonRiderKnotWeaverConstants` through `graphDb.execute`, in explicit transactions. Implements exist, create, read, readAll, update, delete, enable/disable, role grant/remove, and group operations (existGroup, readGroup, readAllGroups, addToGroup, removeFromGroup, enableGroup, disableGroup), plus `clear()` and `createSchema()`. Reads use `KnotWeaverMapper` to turn nodes into `Feature`s, their strategies and properties.
- `PropertyStoreKnotWeaver` (extends `AbstractPropertyStore`) - property store on the same graph: `existProperty`, `createProperty` (builds a Cypher CREATE string and throws `PropertyAlreadyExistException` on duplicates), `readProperty`, `updateProperty`, and the remaining property operations, using `KnotWeaverMapper.fromNode2Property`.
- `package-info.java` - package marker only.
