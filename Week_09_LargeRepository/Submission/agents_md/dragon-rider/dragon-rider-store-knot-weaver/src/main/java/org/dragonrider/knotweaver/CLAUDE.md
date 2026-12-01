# dragon-rider-store-knot-weaver/src/main/java/org/dragonrider/knotweaver

Root package `org.dragonrider.knotweaver`. Parent: [../CLAUDE.md](../CLAUDE.md).

## Subfolders
- [mapper/](mapper/CLAUDE.md) - `KnotWeaverMapper`, Neo4j node to Feature/ToggleDoctrine/Property conversion.
- [store/](store/CLAUDE.md) - `RelicVaultKnotWeaver` and `PropertyStoreKnotWeaver`, the store implementations.

## Classes in this package
- `DragonRiderKnotWeaverConstants` - node attribute names (`uid`, `enable`, `roles`, `description`, `type`, `initParams`, `name`, `value`, `fixedValues`) and all the Cypher query strings (exists, read feature/property/all, group lookups, enable/disable, add to group, etc.). Uses `{param}` placeholders and the result alias `NB`.
- `DragonRiderKnotWeaverLabels` - enum of node labels: `DRAGONRIDER_FEATURE`, `DRAGONRIDER_FEATURE_GROUP`, `DRAGONRIDER_PROPERTY`, `DRAGONRIDER_FEATURE_PROPERTY`, `DRAGONRIDER_FLIPPING_STRATEGY`.
- `DragonRiderKnotWeaverRelationShips` - enum of relationship types: `STRATEGY_OF`, `MEMBER_OF`, `PROPERTY_OF`.
- `package-info.java` - package marker.
