# static/CLAUDE.md

Path: `src/main/resources/static/`

Static web assets of the Thymeleaf admin console. Views reference them with `th:src="@{static/...}"`/`th:href`, so they are served through the console servlet's static resource handling (`StaticResourceController`, view name `static`) from the classpath.

Subfolders:
- [css/](css/CLAUDE.md) - Bootstrap 2, Font Awesome, DataTables, project styles.
- [js/](js/CLAUDE.md) - console scripts plus jQuery, jqPlot, Bootstrap, DataTables.
- [img/](img/CLAUDE.md) - logos, flags, icons, backgrounds.
- [font/](font/CLAUDE.md) - Font Awesome 3.2.1 font files.

Parent: [../CLAUDE.md](../CLAUDE.md)
