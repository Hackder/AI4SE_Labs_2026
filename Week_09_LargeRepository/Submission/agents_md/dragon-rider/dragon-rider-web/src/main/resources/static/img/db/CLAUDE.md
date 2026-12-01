# static/img/db/CLAUDE.md

Path: `src/main/resources/static/img/db/`

Logos (PNG, `db-<name>.png`) for storage back-ends: e.g. `db-inmemory`, `db-jdbc`, `db-mongo`, `db-oracle`, `db-postgres`, `db-sqlserver`, `db-maria`, `db-eureka`, `db-jhipster`, `db-terracotta` plus the renamed store modules (`db-dragon-hoard`, `db-ember-forge`, `db-goblin-vault`, `db-wyvern-spring`, `db-titan-vault`, ... about 25 files).

Used by `views/view-home.html` (path built as `static/img/db/db-` + bean value + `.png` for feature store, property store, monitoring and caching) and statically by `views/view-infos.html`. File name suffix must match the name each store reports.

Parent: [../CLAUDE.md](../CLAUDE.md)
