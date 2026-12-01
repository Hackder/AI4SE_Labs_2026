# src/main/java/org/dragonrider/web/embedded

Parent: [web/](../CLAUDE.md)

Older "embedded" console that renders HTML by string substitution instead of Thymeleaf. No subfolders. The package javadoc says it provides servlet and tags to work with features.

- `HeraldServlet` (`HttpServlet`): standalone console servlet. `init` reads the provider class name from the init parameter `ConsoleConstants.PROVIDER_PARAM_NAME`, obtains the `DragonRider` and stores it in the servlet context under `DRAGONRIDER`. `doGet` picks a page from the `view` parameter (`pageCore` or `pageMonitoring`) or serves embedded resources/JSON; `doPost` handles multipart import and operations (`workWithFeature`, `workWithProperties`: enable/disable, create/update/delete, fixed values, toggle group, export). `getDragonRider()` throws `IllegalStateException` if not initialized (needs load-on-startup).
- `ConsoleOperations` (final, static): shared write operations: `createFeature`, `createProperty`, `updateProperty`, `updateFeatureDescription`, `importFile` (reads an uploaded stream), `exportFile` (streams an export to the response with `IOUtils.copy`), and `updateToggleDoctrine` for strategy changes.
- `ConsoleRenderer` (final, static): builds pages from template files (`renderPage`, `renderPageMonitoring`), table rows for features, properties and audit, group and permission lists, message boxes, and serves CSS/JS via `renderResources`. A static initializer maps simple type names (Byte, Integer, Boolean, ...) to concrete `Property*` class names.
- `ConsoleConstants`: constants for this servlet (content types, `rsc`/`css`/`js` resource parameters and embedded file names `dragonrider-embedded.css/.js`, `op`/`ope`/`view` parameters, operation codes, provider parameter). Largely overlaps with [bean/](../bean/CLAUDE.md) `WebConstants`, which belongs to the newer controller stack.
