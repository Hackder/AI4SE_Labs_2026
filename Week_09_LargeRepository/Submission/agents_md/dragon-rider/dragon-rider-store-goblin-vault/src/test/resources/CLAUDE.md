# dragon-rider-store-goblin-vault/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder with two test resource files (no subfolders).

- `dragon-rider.xml`: sample DragonRider feature/property definitions (`<dragon-rider>` root, namespace `http://www.dragon-rider.org/schema/dragon-rider`, schemaLocation pointing at `dragon-rider-1.4.0.xsd`). Starts with `AwesomeFeature` and `first` (with a `security` block). Test classes call `importFeaturesFromXmlFile("dragonrider.xml")` / `importPropertiesFromXmlFile("dragonrider.xml")`; note that name differs from this file's name.
- `goblin-vault-site.xml`: Hadoop-style `<configuration>` file with properties such as `goblin-vault.cluster.distributed=false` and `goblin-vault.zookeeper.quorum` (an IP address). It is the kind of file `GoblinVaultConnection(String xmlConf, boolean)` loads as a resource. No test in this module references it by name.
