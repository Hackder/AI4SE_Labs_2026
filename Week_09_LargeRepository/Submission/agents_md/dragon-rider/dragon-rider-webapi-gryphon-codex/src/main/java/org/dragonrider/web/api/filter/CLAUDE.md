# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/filter

Package `org.dragonrider.web.api.filter`: API key filtering and Jersey event logging. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `ApiKey` - POJO with `userId`, `value`, `expirationTime` (`Date`).
- `ApiKeyValidatorFilter` - `ContainerRequestFilter`; requires header `X-DRAGONRIDER-APIKEY`, the key must be in a static map of `ApiKey`s (`setValidApiKeysMap`) and not expired; otherwise `WebApplicationException` 401.
- `JerseyApplicationEventListener` - `@Provider` `ApplicationEventListener` logging initialization events; returns a `JerseyRequestEventListener` per request. Registered by the application class.
- `JerseyRequestEventListener` - `@Provider` `RequestEventListener`; logs exceptions (`ON_EXCEPTION`) as errors and other events at debug level.
