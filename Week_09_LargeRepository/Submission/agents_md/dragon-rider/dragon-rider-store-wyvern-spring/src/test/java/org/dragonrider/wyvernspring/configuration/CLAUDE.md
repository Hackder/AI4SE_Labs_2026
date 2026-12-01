# dragon-rider-store-wyvern-spring/src/test/java/org/dragonrider/wyvernspring/configuration

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `ESConfigurationTest` - Spring `@Configuration` with `@EnableElasticsearchRepositories`; defines an `ElasticsearchTemplate` and a `TransportClient` bean built from `elasticsearch.host` and `elasticsearch.ports` (split on `;`), matching `src/test/resources/es.properties`. It contains no test methods.
