# dragon-rider-store-titan-vault/src/main/java/org/dragonrider/titanvault

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.titanvault`: connection configuration and constants.

- `TitanVaultConnection`: fluent builder/holder for the cluster connection. Setters such as `addNode`, `nodes`, `userName`, `password`, `connectionString`, `featureBucketName`, `propertyBucketName`, `auditBucketName` (plus matching passwords), `auditView`, `titanvaultEnvironment`; lifecycle methods `initCluster`, `initFeatureBuckets`, `initPropertyBucket`, `initAuditBucket`, getters `getCluster`, `getFeaturesBucket`, `getPropertiesBucket`, `getAuditBucket`, and `closeBuckets`/`disconnect`.
- `TitanVaultConstants`: server port numbers and default bucket names `dragonriderFeatures`, `dragonriderProperties`, `dragonriderAudit`, and default audit view name (the `Event` class name).

Subfolders:
- [mapper/](mapper/CLAUDE.md): feature and property to `JsonDocument` mappers.
- [store/](store/CLAUDE.md): feature store, property store and an event view stub.
