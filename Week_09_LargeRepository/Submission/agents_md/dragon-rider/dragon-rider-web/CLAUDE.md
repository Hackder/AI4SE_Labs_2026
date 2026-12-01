# dragon-rider-web/CLAUDE.md

Path: `dragon-rider-web/` (Maven jar module `org.dragon-rider:dragon-rider-web`, parent `dragon-rider-parent` 1.8.3)

## Purpose
Web administration console for DragonRider feature toggles: lets operators view/toggle features and properties, import/export XML, see usage charts, time series and audit, and also provides JSP tags and a Thymeleaf dialect to use toggles in pages.

## Entry points
- `DragonRiderServlet` (servlet; init param `runeprovider` selects the provider class, `customCSS` for a custom stylesheet) and its subclass `DragonRiderDispatcherServlet`: set up DragonRider, a Thymeleaf engine (templates `views/view-*.html`) and map paths to controllers (Home, Infos, Features, Properties, Settings, Audit, FeatureUsage, TimeSeries, NotFound, StaticResource, Operations).
- `embedded/HeraldServlet`: lightweight console rendered with `ConsoleRenderer` from the `dragon-rider-template.html` templates, no Thymeleaf.
- JSP tags `enable` / `disable` (`FeatureTagEnable`, `FeatureTagDisable`) declared in `META-INF/tags/dragon-rider.tld`.
- Thymeleaf dialect `DRAGONRIDERDialect` with enable/disable attribute processors.
Java code is documented in [src/main/java/CLAUDE.md](src/main/java/CLAUDE.md).

## Configuration
Servlet init params above (declared in the host app's web.xml); sample `dragon-rider.xml` and `jetty.xml` and i18n bundles (en, fr, de, es, ja, pt_BR) in `src/main/resources`.

## Extension points
Custom CSS via `customCSS`; custom `runeprovider` class; add i18n bundle files; add controllers (`AbstractController` subclasses registered in the servlet) with a matching `views/view-<name>.html`.

## Dependencies
Sibling `dragon-rider-core` (same version). Third party: thymeleaf 3.0.11, commons-io, commons-fileupload, JSTL/taglibs-standard, jaxb-api/activation, servlet and jsp APIs (provided), jcl-over-slf4j; test: junit, mockito, spring-test, servlet-api 3.1.

## Contents
- [src/](src/CLAUDE.md) - main (java + resources) and test.

Parent: [../CLAUDE.md](../CLAUDE.md)
