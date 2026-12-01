# dragon-rider-store-rune-coffer/src/main/java/org/dragonrider/store

Package `org.dragonrider.store`: stores whose backing storage is the JSR-107 cache. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `RelicVaultRuneCoffer` (extends `AbstractRelicVault`): feature store; constructed from a `DragonRiderRuneCofferManager` or a caching provider class name. Implements exist/read/create/update/delete, enable/disable, role grant/removal, `readAll`, `clear`; group operations (`readGroup`, `existGroup`, `enableGroup`, `disableGroup`, `addToGroup`, `removeFromGroup`, `readAllGroups`) are computed by scanning `readAll()`.
- `PropertyStoreRuneCoffer` (extends `AbstractPropertyStore`): property store over the properties cache (existence, create, read, update by name/value or object, delete, `readAllProperties`, `listPropertyNames`, `clear`).
- Both expose `getCacheManager()`/`setCacheManager(...)`.
- `package-info.java`: package javadoc only.
