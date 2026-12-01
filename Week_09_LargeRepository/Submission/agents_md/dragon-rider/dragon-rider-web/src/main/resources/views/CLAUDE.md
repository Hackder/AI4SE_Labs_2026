# views/CLAUDE.md

Path: `src/main/resources/views/`

Thymeleaf HTML templates of the admin console. The `ClassLoaderTemplateResolver` in `DragonRiderServlet.initializeTemplateEngine()` uses prefix `views/view-` and suffix `.html`, so a controller returning view `home` renders `view-home.html`. Messages come from the `dragon-rider-messages*.properties` bundles (`#{...}`).

Page templates (one per controller view): `view-home.html` (dashboard, store/security logos), `view-features.html`, `view-properties.html`, `view-settings.html`, `view-infos.html`, `view-featureUsage.html` and `view-timeSeries.html` (jqPlot charts), `view-audit.html` (DataTables + datetime picker), `view-404.html`.

Shared fragments included with `th:include`:
- `view-header.html` - `head` fragment: meta tags, favicon, Bootstrap/Font Awesome/style CSS, jQuery, bootstrap.js, base.js, dragon-rider.js.
- `view-navbar.html` - `navbar`, `subnavbar`, `subnavbarback`, `subnavbarproperties` fragments, language switch (`?lang=`).
- `view-messages.html` - `messagebar` fragment (alert from `msgInfo`/`msgType`).
- `view-modal-home.html`, `view-modal-features.html`, `view-modal-properties.html` - modal dialogs (create schema, import XML, create/edit/delete feature and property, etc.).

Assets are referenced from [../static/](../static/CLAUDE.md). Java side: [../../java/CLAUDE.md](../../java/CLAUDE.md).

Parent: [../CLAUDE.md](../CLAUDE.md)
