# dragon-rider/dragon-rider-store-ember-ledger/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Test fixtures on the test classpath. No subfolders.

- `dragon-rider-properties.xml` - DragonRider XML (schema `dragon-rider-1.4.0.xsd`) defining properties `a` (value AMER with fixedValues AMER/EAST), `b`=12, `c`=12.5, `d`=true, `e`=hello (with description), `f`=12,13,14, `g`=DEBUG with type `PropertyLogLevel`. The tests load it as `InMemoryPropertyStore("dragonrider-properties.xml")` (note the file name differs: `dragon-rider-` vs `dragonrider-`; the in-memory store presumably resolves it; not verified here).
- `dragon-rider-configuration.xml` - another DragonRider XML with typed sample properties (propInt, propLong, propString, propBool, propList, name=Connor, ...). Not referenced by the three tests in this module.
- `application.properties` - plain key=value version of properties a..g from the XML (comment says properties cannot reflect the whole XML file). Not referenced directly by the tests.
