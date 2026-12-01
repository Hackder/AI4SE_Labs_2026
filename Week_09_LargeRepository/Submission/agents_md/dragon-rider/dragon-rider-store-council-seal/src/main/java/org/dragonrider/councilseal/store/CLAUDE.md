# dragon-rider-store-council-seal/src/main/java/org/dragonrider/councilseal/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Public store classes backed by Consul. Leaf folder (also has `package-info.java`).

- `RelicVaultCouncilSeal`: extends `KeyValueRelicVault<String>`; stores feature state. No-arg constructor, or `(CouncilSealConnection)` which uses a `JsonStringFeatureMapper` (JSON strings as values).
- `PropertyStoreCouncilSeal`: extends `KeyValuePropertyStore<String>`; stores properties the same way with a `JsonStringPropertyMapper`.

Both delegate all I/O to `CouncilSealConnection`.
