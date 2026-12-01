# src/test/java/org/dragonrider/test/parser/

Tests for XML configuration parsing (`org.dragonrider.conf.XmlParser`, `XmlConfig`) against the XSD in `src/main/resources`.

## Classes
- `XmlParserTest`: parsing of properties and features XML, including invalid cases (missing name/value/class, invalid type, unexpected tags, null values).
- `FeatureXmlParserTest`: loading feature files (`test-featureXmlParserTest-*.xml`), SAX errors, null file, required `uid`/`enable`, invalid stream, import-then-export round trips for features, properties and all.
- `ParameterUtilsTest`: constructor check of the parameter utility class.

Fixtures: `dragon-rider-parser-{all,features,properties}.xml`, `test-feature-ko*.xml`, `test-property*.xml` in [../../../../../resources/CLAUDE.md](../../../../../resources/CLAUDE.md).

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
