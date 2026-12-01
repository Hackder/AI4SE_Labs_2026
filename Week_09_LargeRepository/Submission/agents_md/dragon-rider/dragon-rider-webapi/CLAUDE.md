# dragon-rider-webapi

Parent: [dragon-rider/](../CLAUDE.md)

Purpose: JAX-RS (jsr311) REST API exposing a DragonRider deployment: feature store, groups, property store, monitoring and feature checks, documented with Swagger annotations. It is a jar library with no server of its own; the hosting web app must register the resources and providers.

Entry points (all under `src/main/java/org/dragonrider/web/api`):
- Resources in `resources/`: `DragonRiderResource` (`/dragonrider`), `RelicVaultResource`, `FeatureResource`, `GroupResource`, `PropertyStoreResource`, `PropertyResource`, `MonitoringResource`.
- Providers: `DragonRiderJacksonMapper` (Jackson `ObjectMapper` resolver), `RuntimeExceptionMapper` (exception to HTTP status).
- `DragonRiderSwaggerConfiguration`: Swagger `BeanConfig` scanning `org.dragonrider.web.api.resources`.

Configuration: no resource files. Swagger setup is in code. Maven: parent `org.dragon-rider:dragon-rider-parent:1.8.3`, license resolver property `license.licenseResolver`.

Extension points: subclass `AbstractResource` for new resources (gives access to `EventRepository`, `RelicVault`, `PropertyStore`); add DTOs in `resources/domain`; `DragonRiderSecurityContext` / `DRAGONRIDERSecurityContextHolder` carry the authenticated user and roles.

Dependencies (pom.xml): sibling modules `dragon-rider-core` and `dragon-rider-utils-json` (both `${project.version}`); external `jsr311-api` (optional), `swagger-annotations`, `swagger-jaxrs`, `jackson-annotations`, `jsr250-api` 1.0; `junit` (test).

Subfolders:
- [src/](src/CLAUDE.md): standard Maven layout, only `main/java`.
