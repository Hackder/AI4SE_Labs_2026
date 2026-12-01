# dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test

Package `org.dragonrider.web.api.test`. Parent: [../CLAUDE.md](../CLAUDE.md)

## Files

- `ApiKeyBeanTest` - JUnit test of the `ApiKey` bean.
- `Base64EncodingTest` - checks production of an HTTP Basic header (`testProduceHTTBasicHeader`).
- `JacksonMarshallingTest` - checks Jackson marshalling (`testMarshall`).
- `SampleDragonRiderJersey2Application` - test application extending `DragonRiderApiApplicationGryphonCodex`; its `ApiConfig` enables documentation, host localhost, port 3388, web context `webapi`, no security. Used by the embedded Grizzly tests.

## Subfolders

- [embedded/](embedded/CLAUDE.md) - tests on an embedded Grizzly server.
- [filter/](filter/CLAUDE.md) - unit tests of the API key, authentication and authorization filters.
- [it/](it/CLAUDE.md) - `JerseyTest`-based integration tests of the REST resources.
