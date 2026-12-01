# src/main/resources/CLAUDE.md

Path: `src/main/resources/`

Classpath resources of dragon-rider-web.

Files here:
- `dragon-rider-messages.properties` (default) plus `_en`, `_fr`, `_de`, `_es`, `_ja`, `_pt_BR` - i18n bundles with keys grouped by prefix (`navbar.*`, `home.*`, `modal.*`, `feature.*`, `property.*`, `monitoring.*`, `timeseries.*`, `audit.*`, `setting.*`, `infos.*`). Consumed by the Thymeleaf `CustomMessageResolver` (java side).
- `dragon-rider-template.html` and `dragon-rider-monitoring.html` - HTML page templates for the embedded (servlet-rendered, non-Thymeleaf) console; they contain `{SERVLET_CONTEXT}` placeholders linking `?rsc=css` / `?rsc=js` and an inlined base64 logo. `ConsoleRenderer`/`HeraldServlet` fill them.
- `dragon-rider-embedded.css` (Bootstrap 2.3.2 adapted) and `dragon-rider-embedded.js` (bundled jQuery 1.9.1) - served by the embedded console for those `rsc` requests.
- `dragon-rider.xml` - sample feature configuration (schema `dragon-rider-1.4.0.xsd`): features such as `first`, `AwesomeFeature`, `f1`..`f6`, groups `GRP0`/`GRP1`, a role-protected `dragon-rider.consoleAdmin.authenticated` feature, custom properties with fixed values, an expression flip strategy, and global properties `a`..`g`. Looks like demo/test data.
- `jetty.xml` - Jetty `HttpConfiguration` (port from `jetty.port`, default 8080; secure port 8443; buffer/header sizes) for running the console under Jetty.

Caveat: `ConsoleConstants` in java refers to `dragonrider-embedded.css`, `dragonrider-embedded.js`, `dragonrider-template.html` and `dragonrider-monitoring.html` (no hyphen), whereas the files here are named `dragon-rider-*`; check this before relying on the embedded console.

Subfolders:
- [views/](views/CLAUDE.md) - Thymeleaf page templates and fragments.
- [static/](static/CLAUDE.md) - css, js, img, font assets.
- [META-INF/](META-INF/CLAUDE.md) - JSP tag library descriptor.

Parent: [../CLAUDE.md](../CLAUDE.md)
