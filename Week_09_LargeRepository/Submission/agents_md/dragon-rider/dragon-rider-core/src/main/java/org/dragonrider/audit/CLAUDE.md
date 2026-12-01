# dragon-rider-core/src/main/java/org/dragonrider/audit

Package `org.dragonrider.audit`: audit and monitoring of feature toggle usage and administration. Events are published asynchronously.

## Classes

- `Event` - serializable, comparable audit record (host, source, user, type, name, action, duration, value, ...); `toJson()`.
- `EventBuilder` - fluent builder (`feature`, `group`, `property`, `action`, `type`, `value`, `duration`, `name`), can be created from a `DragonRider`.
- `EventConstants` - action names (`toggle-on`, `create`, `checkOn`, `checkOff`, `create-schema`, ...) and target names.
- `EventPublisher` - submits events to a fixed `ThreadPoolExecutor` (defaults: queue 100, pool 4, submit timeout 2000 ms), each wrapped in an `EventWorker`; custom `ExecutorService` possible.
- `EventWorker` - `Callable<Boolean>` saving one event into an `EventRepository`.
- `EventRejectedExecutionHandler` - handles queue overflow; has a static mock switch (`setMock`).
- `PublisherThreadFactory` - thread factory for the publisher pool.
- `EventQueryDefinition` - time range plus name/action/source/host filters with `match(Event)`.
- `EventSeries` - `TreeSet<Event>` with optional capacity and `getAverageDuration()`.
- `MutableHitCount` - mutable counter used in hit-count maps.

## Subfolders

- [chart/](chart/CLAUDE.md) - bar, pie and time-series chart models.
- [proxy/](proxy/CLAUDE.md) - audit decorators for vault and property store.
- [repository/](repository/CLAUDE.md) - event repository interface and in-memory/JDBC implementations.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
