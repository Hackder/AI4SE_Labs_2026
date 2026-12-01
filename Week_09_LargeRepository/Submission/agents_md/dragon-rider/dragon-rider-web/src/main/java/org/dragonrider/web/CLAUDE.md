# src/main/java/org/dragonrider/web

Parent: [dragonrider/](../CLAUDE.md)

Root package of the web console module. It holds the two servlets; everything else is in subpackages.

Classes here
- `DragonRiderServlet` (extends `HttpServlet`): base servlet. `init` reads the init parameter `runeprovider` (a class name), calls its static `getInstance()` to get a `RuneProvider`, takes the `DragonRider` from it and publishes it in the servlet context as `DRAGONRIDER`; an optional `customCSS` init parameter is published too. It builds the Thymeleaf `TemplateEngine` (classpath resolver, prefix `views/view-`, suffix `.html`, HTML mode, template cache TTL 1 hour, `CustomMessageResolver`), creates `StaticResourceController` and `OperationsController`, and registers the page controllers (home, infos, features, properties, settings, 404, audit, featureUsage, timeSeries) into a `static` map keyed by view name. Initialization failures are rethrown as `IllegalArgumentException`. `getDragonRider()` throws if not initialized.
- `DragonRiderDispatcherServlet` (extends `DragonRiderServlet`): the servlet to map. The target view is the first path segment of `pathInfo` (default `home`). GET: `static` goes to `StaticResourceController`, `api` to `OperationsController`, a known view to its controller (content type forced to `text/html`), else 404. POST: `api` or a known view. Response encoding is UTF-8.
- `package-info.java`: package javadoc only.

Subfolders
- [bean/](bean/CLAUDE.md): `WebConstants`, `HomeBean`, `Interval`.
- [console/](console/CLAUDE.md): message resolver and image provider helpers.
- [controller/](controller/CLAUDE.md): page controllers, JSON API and static resource controller.
- [embedded/](embedded/CLAUDE.md): older string-template console (`HeraldServlet`, renderer, operations).
- [taglib/](taglib/CLAUDE.md): JSP tags enabling/disabling content by feature.
- [thymeleaf/](thymeleaf/CLAUDE.md): Thymeleaf message resolver and dialect pieces.
- [utils/](utils/CLAUDE.md): `FileUtils`, `WebUtils`.
