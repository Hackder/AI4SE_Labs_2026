# dragon-rider-store-goblin-vault

Parent: [../CLAUDE.md](../CLAUDE.md)

**Purpose:** persistence backend that stores DragonRider features, properties and audit events in a GoblinVault (HBase-client based) database. Jar module with parent `dragon-rider-parent` 1.8.3.

**Entry points:** `RelicVaultGoblinVault` (features), `PropertyStoreGoblinVault` (properties), `EventRepositoryGoblinVault` (audit events), all taking a `GoblinVaultConnection`. Each has `createSchema()` to create its HBase table (`dragonrider_features` with families f/p, `dragonrider_properties` family p, `dragonrider_audit`). `README.MD` documents the HBase shell table layout.

**Configuration:** ZooKeeper quorum/port given to `GoblinVaultConnection` (defaults `localhost`, 2181), or an XML resource (see `goblin-vault-site.xml` in test resources). Keys and defaults are in `GoblinVaultConstants`.

**Extension points:** the mappers (`GoblinVaultFeatureMapper`, `GoblinVaultPropertyMapper`, `GoblinVaultEventMapper`) implement core mapper interfaces over HBase `Put`.

**Dependencies (pom.xml):** siblings `dragon-rider-core` and `dragon-rider-utils-json` (both `${project.version}`); `hbase-client` 1.3.1 (jdk.tools excluded); test scope: `dragon-rider-test`, junit, jcl-over-slf4j, logback-classic.

Subfolder:
- [src/](src/CLAUDE.md): main code and (ignored) tests.
