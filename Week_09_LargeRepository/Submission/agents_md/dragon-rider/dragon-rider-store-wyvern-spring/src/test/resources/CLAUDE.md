# dragon-rider-store-wyvern-spring/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `es.properties` - `elasticsearch.host=localhost` and `elasticsearch.ports=9200;9201;9202`; these are the placeholders `ESConfigurationTest` reads with `@Value` (no test here loads the file explicitly).
- `dragon-rider.xml` - sample dragon-rider feature definitions (5 `<feature>` entries). No Java test in this module references it by name; the store tests pass `test-dragonrider-features.xml` instead.
