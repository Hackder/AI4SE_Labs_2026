# dragon-rider/dragon-rider-citadel-watch/src/main/java/org/dragonrider/citadelwatch

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.citadelwatch`: Spring-annotated JMX MBeans over DragonRider.

- `DRAGONRIDERMBean` - `@Component` + `@ManagedResource(objectName = "org.dragonrider.citadelwatch:type=DRAGONRIDER")`; autowires a `DragonRider` (also get/set `getDragonRider`/`setDragonRider`). Attribute `FeaturesStatus` (`getFeaturesStatus()`: Map feature id to enabled flag). Operations: `enableFeature(featureId)`, `disableFeature(featureId)`, `getPermissions(featureId)` (roles of the feature), `grantRoleOnFeature(authRole, featureId)` and `removeAuthRoleFromFeature(authRole, featureId)` (both through `getRelicVault()`). Note the README documents slightly different names (e.g. `getFeatureAuthRoles`, `addAuthRoleToFeature`) and the older ObjectName `org.dragon-rider.citadel-watch:type=DRAGONRIDER`.
- `RelicVaultMBeanSpring` - `@Component` MBean (`type=RelicVaultMBeanSpring`) implementing `RelicVault` and delegating to an `internalStore` field. Only `enable`, `disable`, `exist`, `create`, `read` delegate (and are annotated as managed operations); all other interface methods are empty stubs returning null/false. The `internalStore` has no setter or injection in this file.
- `RelicVaultMBean` - empty class.
- `package-info.java` - package javadoc.

## Subfolders
- [client/](client/CLAUDE.md) - three empty client placeholder classes.
