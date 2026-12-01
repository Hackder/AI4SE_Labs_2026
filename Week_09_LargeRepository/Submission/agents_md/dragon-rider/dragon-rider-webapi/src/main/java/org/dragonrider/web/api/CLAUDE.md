# dragon-rider-webapi/src/main/java/org/dragonrider/web/api

Parent: [web/](../CLAUDE.md)

Root package `org.dragonrider.web.api` of the REST API.

Subfolders:
- [resources/](resources/CLAUDE.md): JAX-RS resources, exception mapper, and DTO beans in its `domain/` subpackage.
- [security/](security/CLAUDE.md): JAX-RS `SecurityContext` implementation and a thread-local holder.

Classes here:
- `DragonRiderJacksonMapper`: `@Provider` extending `DragonRiderCustomObjectMapper` (from the utils-json module) and implementing `ContextResolver<ObjectMapper>`; returns the shared default object mapper.
- `DragonRiderSwaggerConfiguration`: final class whose static initializer builds a Swagger `BeanConfig` (title "DRAGONRIDER WebAPI", resource package `org.dragonrider.web.api.resources`, Apache 2.0 license, scanning enabled) and registers it with `ScannerFactory`; `getBeanConfig()` exposes it.
- `package-info.java`: package doc.
