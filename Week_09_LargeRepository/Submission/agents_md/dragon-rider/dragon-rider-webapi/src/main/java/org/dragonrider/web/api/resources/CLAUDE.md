# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/resources

Parent: [api/](../CLAUDE.md)

JAX-RS (jsr311) resources annotated with Swagger `@Api`, all JSON by default and all extending `AbstractResource`.

Subfolders:
- [domain/](domain/CLAUDE.md): DTO beans (`FeatureApiBean`, `PropertyApiBean`, chart beans, ...) used as request/response bodies.

Key classes:
- `AbstractResource`: base class giving access to the `EventRepository`, `RelicVault` and `PropertyStore` (getters; property store has a setter).
- `DragonRiderResource` (`/dragonrider`): GET status (`DragonRiderStatusApiBean`), GET security status, GET/POST `check/{uid}` (text/plain feature-enabled check; POST takes form params).
- `RelicVaultResource` (`/dragonrider/store`): store info, list features and groups, clear, create schema, get/clear cache.
- `FeatureResource` (`/dragonrider/store/features/{uid}`): GET, PUT (upsert), DELETE, and POST operations enable, disable, grant/remove role, add/remove group.
- `GroupResource` (`/dragonrider/store/groups/{groupName}`): GET, POST enable/disable.
- `PropertyStoreResource` (`/dragonrider/propertyStore`): store info, list properties, clear, create schema, get/clear cache.
- `PropertyResource` (`/dragonrider/propertyStore/properties/{name}`): GET, PUT, DELETE, POST update.
- `MonitoringResource` (`/dragonrider/monitoring`): global monitoring status and per-feature monitoring (`/{uid}`).
- `RuntimeExceptionMapper`: `@Provider` mapping `RuntimeException` to a text/plain response; maps feature/group/property not-found exceptions (and others) to an HTTP status via `getStatus`.
- `package-info.java`: package doc.
