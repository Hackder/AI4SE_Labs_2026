# dragon-rider-core/src/main/java/org/dragonrider/audit/chart

Package `org.dragonrider.audit.chart`: serializable chart data models built from audit events (rendered as JSON for the web console).

## Classes

- `AbstractChart` - serializable base with a title.
- `BarChart` - chart of `Serie<Integer>` bars (`getChartBars()`), with `toJson()`.
- `PieChart` - chart of `Serie<Integer>` sectors (`getSectors()`), with `toJson()`.
- `Serie<V>` - label, value and optional color; the unit used by bar/pie charts and time series.
- `TimeSeriesChart` - time-slotted chart: `initSlots(from, to, TimeUnit)`, `addEvent(Event)`, `createNewSerie(id)`; holds series of `Map<String, MutableHitCount>` per slot, with a configurable `SimpleDateFormat`.

Built by `AbstractEventRepository` (see [../repository/](../repository/CLAUDE.md)).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
