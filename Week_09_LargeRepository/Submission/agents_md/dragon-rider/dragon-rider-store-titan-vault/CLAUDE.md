# dragon-rider-store-titan-vault

Parent: [../CLAUDE.md](../CLAUDE.md)

**Purpose:** backend store for DragonRider that keeps features and properties as JSON documents in TitanVault buckets (Couchbase-style client). Per `README.md`, only feature and property stores exist; the event repository is not implemented. Jar module with parent `dragon-rider-parent` 1.8.3.

**Entry points:** `RelicVaultTitanVault` (features), `PropertyStoreTitanVault` (properties), both built from a `TitanVaultConnection`; wire them into `DragonRider` with `setRelicVault(...)` and `setPropertiesStore(...)` as shown in `README.md`.

**Configuration:** `TitanVaultConnection` fluent settings (nodes, user name, password, bucket names/passwords). Default buckets: `dragonriderFeatures`, `dragonriderProperties`, `dragonriderAudit`. Buckets and primary indexes must be created manually (`createSchema()` is unsupported); the README gives the `CREATE PRIMARY INDEX` statements.

**Extension points:** `FeatureTitanVaultMapper` and `PropertyTitanVaultMapper` (JSON document mapping).

**Dependencies (pom.xml):** siblings `dragon-rider-core` and `dragon-rider-utils-json` (`${project.version}`); `java-client` 2.5.2 (property `titan-vault.client.version`); `jcl-over-slf4j`, `logback-classic`; test scope: `dragon-rider-test`, junit.

Subfolder:
- [src/](src/CLAUDE.md): main code and tests.
