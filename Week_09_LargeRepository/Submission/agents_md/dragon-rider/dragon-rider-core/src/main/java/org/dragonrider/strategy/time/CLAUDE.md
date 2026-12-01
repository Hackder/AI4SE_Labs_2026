# dragon-rider-core/src/main/java/org/dragonrider/strategy/time

Package `org.dragonrider.strategy.time`: time-based toggle doctrines.

## Classes

- `ReleaseDateFlipStrategy` - enabled once a release date is reached; date pattern `yyyy-MM-dd-HH:mm` (`DATE_PATTERN`). Uses a shared static `SimpleDateFormat` (`SDF`), which is not thread-safe.
- `OfficeHourStrategy` - enabled during per-weekday hour intervals; parses interval expressions, supports an `overridedDate` context value (`OVERRIDE_DATE`) for testing.
- `HourInterval` - from/to time-of-day interval with `matches()` / `matches(Calendar)`.

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
