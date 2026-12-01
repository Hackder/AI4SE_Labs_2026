# dragon-rider-webapi-gryphon-codex

Maven module `org.dragon-rider:dragon-rider-webapi-gryphon-codex` (jar, parent `dragon-rider-parent` 1.8.3): a Jersey 2.x (JAX-RS 2.0) implementation of the DRAGONRIDER REST API, plus HTTP client stores for talking to such an API. Parent: [../CLAUDE.md](../CLAUDE.md)

## Entry points

- `org.dragonrider.web.api.DragonRiderApiApplicationGryphonCodex` - abstract Jersey `ResourceConfig`; subclass it and implement `getWebApiConfiguration()` to serve the API.
- `RelicVaultHttp` and `PropertyStoreHttp` (`org.dragonrider.web.jersey2.store`) - client stores that call a remote API.

## Configuration

Behaviour is driven by an `ApiConfig` returned from the subclass: authentication (`isAuthenticate`), authorization (`isAutorize`, JSR-250 annotations), Swagger documentation (`isDocumentation`, host, port, web context, version). API keys and users with permissions are held in `ApiConfig`. `ApiConfigBuilder` is used in tests to build secured configs.

## Extension points

Subclass the application class; add Jersey providers by registering them; `ApiKeyValidatorFilter` can be given a map of `ApiKey`s.

## Sibling dependencies (pom.xml)

`dragon-rider-webapi` (core API resources; its jsr311-api is excluded), `dragon-rider-utils-json`, and test-scope `dragon-rider-test`. Third-party: Jackson (json, xml, yaml, joda, jaxrs), Jersey 2 (client, server, servlet, grizzly connector, test framework), Grizzly servlet, Swagger (`swagger-jersey2-jaxrs`), JSR-250, servlet-api (provided); tests use JUnit, Mockito, spring-test, logback. Surefire forks always, `-Xmx512M`.

## Subfolders

- [src/](src/CLAUDE.md) - `main` (production Java) and `test` (tests and XML resources).
