# dragon-rider-store-council-seal/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder with one file:
- `dragon-rider.xml`: sample configuration (schema `dragon-rider-1.4.0.xsd`) defining features (`AwesomeFeature`, `first` with custom properties and USER role, groups `GRP0`/`GRP1` with an `ExpressionFlipStrategy` `third | second`, ADMINISTRATOR/BETA-TESTER roles) and top-level properties `a`..`g`. The tests reference it as `dragonrider.xml` when importing features/properties into the Consul stores.
