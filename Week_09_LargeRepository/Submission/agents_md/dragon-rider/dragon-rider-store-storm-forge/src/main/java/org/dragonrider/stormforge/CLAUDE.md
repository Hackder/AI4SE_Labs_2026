# dragon-rider-store-storm-forge/src/main/java/org/dragonrider/stormforge

Parent: [../CLAUDE.md](../CLAUDE.md)

Subfolders:
- [store/](store/CLAUDE.md): `RelicVaultStormForge` and `PropertyStoreStormForge`.

Classes:
- `CacheManagerStormForge`: extends `DragonRiderRuneCofferManager`. Constructors: no-arg (config from `XmlConfigBuilder`), `(xmlConfigFileName, Properties)` using a classpath XML config, or `(Config, Properties)`. Non-null `Properties` are installed with `System.setProperties`. `initCachingProvider` creates a Hazelcast-style instance from the config and wraps it with `HazelcastServerCachingProvider` (JSR-107). Throws `IllegalStateException` without config. Getter/setter for the config.
