# src/main/java/org/dragonrider/web/bean

Parent: [web/](../CLAUDE.md)

Web beans and shared constants. No subfolders.

- `WebConstants`: non-instantiable holder of every string constant of the web console: view names (`home`, `404`, `static`, `api`, `featureUsage`, `timeSeries`, `audit`), content types, embedded resource names, operation codes (`OP_*` such as create/update/delete/enable/disable/rename/copy/import/export/clearCache/toggleGroup, permission and fixed-value ops), graph names (`GRAPH_PIE_*`, `GRAPH_BAR_HITRATIO`), Thymeleaf context keys (`KEY_*`), form parameter names (`uid`, `role`, `desc`, `flipFile`, `groupName`, ...), servlet init params (`runeprovider`, `customCSS`), the `DRAGONRIDER` servlet-context attribute name, the language session key, and role names (`DRAGONRIDER_CONSOLE_READ/WRITE/ADMIN`). Used by the servlets, controllers and taglib.
- `HomeBean`: Serializable view model for the home page. Built from a `DragonRider` it summarizes version, uptime (days/hours/min/sec from start time), the simple class names of the relic vault, property store, event repository, authorization manager, the cache provider name, and feature/group/property counts. Unavailable components default to `"disabled"`. Constructed in `HomeController`.
- `Interval`: simple start/end time (longs) bean with getters/setters.
