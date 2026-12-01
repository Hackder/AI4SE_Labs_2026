# dragon-rider-store-council-seal/src/main/java/org/dragonrider/councilseal

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.councilseal`: the Consul connection layer.

Subfolders:
- [store/](store/CLAUDE.md): `RelicVaultCouncilSeal` and `PropertyStoreCouncilSeal`.

Classes:
- `CouncilSealConnection`: implements `KeyValueDriver<String,String>` on top of the Consul Java client. Default constructor uses `Consul.builder().build()`; another takes a pre-built `Consul` (null is rejected). Lazily exposes `AgentClient`, `HealthClient`, `KeyValueClient`. Implements key exists/delete/get/put, and keeps comma-separated dictionaries of feature and property names under the keys `DRAGONRIDER/FEATURES_DICTIONARY` and `DRAGONRIDER/PROPERTIES_DICTIONARY` (register/unregister/list). `getValue` throws `IllegalArgumentException` if a key is missing.
- `CouncilSealConstants`: key prefixes `DRAGONRIDER/FEATURES/`, `PROPERTIES/`, `AUDIT/`, `HITS/`, `MISS/`.
- `package-info.java`: package marker.
