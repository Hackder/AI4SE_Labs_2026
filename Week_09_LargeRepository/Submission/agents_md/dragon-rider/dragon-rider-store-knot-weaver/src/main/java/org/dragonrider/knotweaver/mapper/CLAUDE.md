# dragon-rider-store-knot-weaver/src/main/java/org/dragonrider/knotweaver/mapper

Package `org.dragonrider.knotweaver.mapper`. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

## Classes
- `KnotWeaverMapper` - final-style utility (private constructor) converting Neo4j `Node`s into dragon-rider domain objects:
  - `fromNode2Feature(Node)` reads `uid`, `enable`, optional `description` and `roles` (String[] becomes permissions set).
  - `fromNode2FlippingStrategy(featureUid, Node)` parses the `initParams` array of `key=value` strings and the `type` class name, then builds the toggle doctrine via `MappingUtil.instanceToggleDoctrine`.
  - `fromNode2Property(Node)` requires `name` and `value` (throws `IllegalArgumentException` otherwise); `type` defaults to the `EstateScroll` class name; optional `description` and `fixedValues`; built through `PropertyFactory`.
- `package-info.java` - package marker only.

Attribute names come from `DragonRiderKnotWeaverConstants` in the parent package.
