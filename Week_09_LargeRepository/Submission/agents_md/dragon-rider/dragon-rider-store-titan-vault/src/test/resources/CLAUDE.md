# dragon-rider-store-titan-vault/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder, one file:
- `dragon-rider.xml`: about 65 lines of sample DragonRider configuration (schema `dragon-rider-1.2.0.xsd`): features such as `AwesomeFeature` and `first` (with a `USER` role) and feature groups `GRP0`, `GRP1`. It is a data fixture for the feature and property store tests, which import XML by name (`dragonrider.xml`, `test-dragonrider-features.xml`); those names differ from this file's name, and both tests are `@Ignore`d.
