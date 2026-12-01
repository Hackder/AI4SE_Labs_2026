# dragon-rider-store-ember-forge/src/main/java/org/dragonrider/emberforge/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Public store classes. Leaf folder.

- `RelicVaultEmberForge`: extends `RelicVaultRuneCoffer` (from the rune-coffer module). Public constructors: no-arg (`Ignition.start()` default), `String xmlConfigFileName`, `EmberForgeConfiguration`, or an existing `EmberForge` node; each wraps it in a `DragonRiderCacheManagerEmberForge`.
- `PropertyStoreEmberForge`: extends `PropertyStoreRuneCoffer` with the same four constructors.
