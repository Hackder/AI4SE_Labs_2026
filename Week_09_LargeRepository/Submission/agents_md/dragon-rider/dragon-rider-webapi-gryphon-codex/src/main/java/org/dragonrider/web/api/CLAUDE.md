# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api

Package `org.dragonrider.web.api`: the Jersey 2 REST API application. Parent: [../CLAUDE.md](../CLAUDE.md)

## Files

- `DragonRiderApiApplicationGryphonCodex` - abstract Jersey `ResourceConfig` and the module's main entry point. Subclasses implement `getWebApiConfiguration()` returning an `ApiConfig` (from `dragon-rider-webapi`). `init()` scans the package of `DragonRiderResource` (resources come from the `dragon-rider-webapi` module), binds the `DragonRider` instance through an HK2 `DragonRiderBinder`, registers the two event listeners, enables the authentication filter (`isAuthenticate`) or authentication plus authorization filters (`isAutorize`), and when `isDocumentation` is set configures and registers Swagger (`BeanConfig`, `ApiListingResource`, `SwaggerSerializers`).
- `package-info.java` - package javadoc ("Implementation of REST API using Jersey 2x").

## Subfolders

- [filter/](filter/CLAUDE.md) - API key bean/filter and Jersey event listeners.
- [security/](security/CLAUDE.md) - authentication and authorization filters, security-context manager.
- [utils/](utils/CLAUDE.md) - `ClientHttpUtils` for Jersey client calls.
