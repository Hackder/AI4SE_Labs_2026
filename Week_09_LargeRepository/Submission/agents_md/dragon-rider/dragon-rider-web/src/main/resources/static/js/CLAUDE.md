# static/js/CLAUDE.md

Path: `src/main/resources/static/js/`

Browser scripts for the admin console.

Own code:
- `dragon-rider.js` - main UI logic (~540 lines): AJAX enable/disable of features (`op=enable|disable&uid=`), delete confirmations, modal fillers for editing features/properties, permissions, custom properties and fixed values editors, and charts (pie hit ratio, sparklines, bar hit ratio, slot update, audit toggle) using jqPlot.
- `base.js` - tiny jQuery init that adds `subnavbar-open-right` to every third subnavbar item.
- `dragon-rider-client.js` - small prototype-based `DragonRiderClient(apiUrl, apiKey)` sketch (French comments, logs to console); looks like an experiment.

Third-party: `bootstrap.js` (Bootstrap 2 plugins), `bootstrap-datetimepicker.min.js`, `jquery.dataTables.min.js` (DataTables 1.10.12).

Subfolders:
- [jquery/](jquery/CLAUDE.md) - jQuery 1.9.1 / 1.7.2.
- [jqplot/](jqplot/CLAUDE.md) - jqPlot charts and plugins.

Parent: [../CLAUDE.md](../CLAUDE.md)
