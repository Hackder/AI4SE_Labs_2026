# dragon-rider-store-storm-forge/src/main/java/org/dragonrider/stormforge/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Public store classes. Leaf folder.

- `RelicVaultStormForge`: extends `RelicVaultRuneCoffer` (rune-coffer module). Constructors: no-arg (default config), `(String xmlConfigFileName, Properties systemProperties)`, `(Config, Properties)`.
- `PropertyStoreStormForge`: extends `PropertyStoreRuneCoffer`; same three constructors plus a public one taking a `CacheManagerStormForge`.
