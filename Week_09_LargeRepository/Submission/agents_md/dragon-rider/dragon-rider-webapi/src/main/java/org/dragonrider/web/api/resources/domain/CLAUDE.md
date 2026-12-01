# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/resources/domain

Parent: [resources/](../CLAUDE.md)

Package `org.dragonrider.web.api.resources.domain`: plain JSON/Swagger-annotated DTO beans returned or accepted by the REST resources. No subfolders.

Key classes:
- `FeatureApiBean`: feature as exposed by the API (uid, enable, description, group, permissions, `ToggleDoctrineApiBean`, map of custom `PropertyApiBean`).
- `ToggleDoctrineApiBean`: toggle strategy (implementation class `type` plus `initParams` map).
- `PropertyApiBean`: property (name, description, class-name `type`, `value`, `fixedValues`).
- `GroupApiBean` (group name + full `FeatureApiBean` list) and `GroupDescApiBean` (group name + feature uid list).
- `RelicVaultApiBean`, `PropertyStoreApiBean`, `EventRepositoryApiBean`, `AuthorizationsManagerApiBean`, `CacheApiBean`: descriptions of the store, property store, event repository, authorisation manager and cache state.
- `DragonRiderStatusApiBean` (final class): global status returned by `GET /dragonrider`.
- Monitoring/chart beans: `FeatureMonitoringApiBean` (featureName, hitCount, `eventsPie`, `barChart`), `PieChartApiBean`, `PieSectorApiBean`, `BarChartApiBean`, `BarSeriesApiBean`.
- `package-info.java`: package doc.
