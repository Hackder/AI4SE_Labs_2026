# src/main/java/org/dragonrider/web/controller

Parent: [web/](../CLAUDE.md)

Page controllers of the Thymeleaf-based admin console. No subfolders. Each controller is registered by `DragonRiderServlet` and selected by `DragonRiderDispatcherServlet` from the first path segment.

Base and contracts
- `AbstractController`: constructed with `(DragonRider, viewName, TemplateEngine)`; `getSuccessView()` is the map key used for dispatch. Its concrete `get(req,res)` resolves the response locale (request `lang` parameter, then session attribute, then cookie), builds a `WebContext` with `uptime`, `version`, and security info (`secure`, `userName`, `userPermissions` from the `AuthorizationsManager`), calls the abstract `get(req,res,ctx)`, turns any Throwable into `msgType=error`/`msgInfo` variables, then renders the view. `post(req,res)` works likewise. Also helpers `isValidParam`, `parseQuery`, `buildQuery` (build an `EventQueryDefinition` from `sd`/`ed` dates) and shared static date formats (`SDF`, `SDFSLOT` are `SimpleDateFormat`, which is not thread-safe).
- `AdminConsoleController`: small interface (`process`, ...) that the abstract class does not implement.

Page controllers (view name)
- `HomeController` (`home`): home page with `HomeBean`; POST handles XML import upload (multipart `flipFile`), `createSchema`, and `clearCache` (clears feature and property caches through the `DragonRiderCacheProxy` if present).
- `FeaturesController` (`features`): enable/disable, permissions add/remove/clear, property removal, group toggle, create/update/rename/copy/delete features (`buildToggleDoctrine` builds the strategy).
- `PropertiesController` (`properties`): create/update/delete/rename/copy properties and add/delete fixed values.
- `SettingsController` (`settings`): toggles audit (`toggleAudit`).
- `InfosController` (`infos`): static "About" page.
- `NotFoundController` (`404`): not-found page.
- `AuditController` (`audit`), `FeatureUsageController` (`featureUsage`), `TimeSeriesController` (`timeSeries`): monitoring pages; GET uses a default `EventQueryDefinition`, POST builds one from the form dates and only fills the date variables; the data itself is fetched by the browser from the `api` endpoints.

Non-page controllers (view name null)
- `OperationsController`: the JSON/file API under `/api/<op>/...`: `export` (file download), `features[/id]`, `properties[/name]`, `featureUsage/<graph>` (pie/bar charts), `timeSeries`, `audit/<uuid>`; unknown op gives 400. Reads from the relic vault, property store and event repository. POST is a no-op.
- `StaticResourceController`: serves `/static/{css|js|font|img}/<file>` from the classpath; each type has an in-memory never-evicted `HashMap` cache (not synchronized); unknown types give a plain-text not-found message.
