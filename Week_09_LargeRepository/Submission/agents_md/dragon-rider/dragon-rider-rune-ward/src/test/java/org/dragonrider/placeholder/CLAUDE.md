# src/test/java/org/dragonrider/placeholder

Tests for placeholder substitution and field autowiring. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `PlaceHolderTest` - Spring JUnit4 test with context `applicationContext-dragonrider-placeholder.xml`. Declares fields annotated `@DRAGONRIDERProperty` (as `PropertyInt`, `Integer`, `int`, an optional missing one, `PropertyExotic`) and `@DRAGONRIDERFeature` (as `Feature`, `Boolean`) to exercise injection.
- `PropertyExotic` - custom `Property<String>` whose `fromString` upper-cases the value; referenced by `pExo` in the test store file.
- `SampleBean` - plain bean with `int p` and `boolean f`, target of the `@...Property{}` / `@...Feature{}` placeholders.
