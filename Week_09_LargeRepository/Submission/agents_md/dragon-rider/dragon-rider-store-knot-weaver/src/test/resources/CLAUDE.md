# dragon-rider-store-knot-weaver/src/test/resources

Test fixtures. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `dragon-rider.xml` - a dragon-rider feature definition file (schema `dragon-rider-1.4.0.xsd`, 5 `<feature>` entries such as `AwesomeFeature` and `first`, with security sections). No Java test in this module references it by name.
- `knot-weaver-queries.properties` - a scratch file of Cypher statements (delete all, create indexes on `DRAGONRIDER_FEATURE(uid)` and `DRAGONRIDER_FEATURE_GROUP(name)`, create sample features, properties and relationships). Not loaded by any Java test here; the tests embed their own Cypher inline. The module `README.md` carries a similar sample dataset.
