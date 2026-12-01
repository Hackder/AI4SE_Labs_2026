# dragon-rider-store-wyvern-spring/src/test/java/org/dragonrider/wyvernspring/server

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `EmbeddedWyvernSpringServer` - test helper with a builder (`clusterName`, `dataDirectory`, `health`) whose `start()` launches a local Elasticsearch `Node` (default cluster name `wyvernspring`, data path `data`) and optionally logs cluster health. Used by the store tests.
