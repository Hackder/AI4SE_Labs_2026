# dragon-rider-utils-json/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder, one file:
- `test-dragon-rider-parser.xml`: a `<features>` XML fixture (about 90 lines) defining features such as `sayHello` and `sayGoodBye` (with a `USER` security role and `custom-properties` of int, double, boolean, string, list and typed values). The parser tests (`FeatureJsonParserTest`, `EventJsonParserTest`) load an XML named `test-dragonrider-parser.xml` through `new DragonRider(...)`; that spelling differs from this file's name, so check the name when working on it.
