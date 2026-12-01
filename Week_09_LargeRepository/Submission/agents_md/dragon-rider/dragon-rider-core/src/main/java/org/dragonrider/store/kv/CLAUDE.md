# dragon-rider-core/src/main/java/org/dragonrider/store/kv

Package `org.dragonrider.store.kv`: generic building blocks for key-value backends (used by the sibling store modules).

## Classes

- `KeyValueDriver<K, V>` (interface) - the backend contract: `existKey/deleteKey/putValue/getValue`, key naming for features, properties, hit counts, misses and audit trail, and registries (`registerFeature`, `getFeatureList`, `registerProperty`, ...).
- `KeyValueRelicVault<VALUE>` (abstract) - `AbstractRelicVault` on top of a driver and a `FeatureMapper<VALUE>`.
- `KeyValuePropertyStore<VALUE>` - `AbstractPropertyStore` on top of a driver and a `PropertyMapper<VALUE>`.
- `KeyValueEventRepository<VALUE>` - `AbstractEventRepository` on a driver: hit counts, history, search and audit trail.

Mappers are in [../../mapper](../../mapper/CLAUDE.md).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
