# dragon-rider-core/src/main/java/org/dragonrider/strategy

Package `org.dragonrider.strategy`: built-in `ToggleDoctrine` implementations (extension point: subclass `RevolvingDoctrine`).

## Classes

- `RevolvingDoctrine` (abstract) - base with init params map, `assertRequiredParameter`, `toJson`, `getType`.
- `PonderationStrategy` - random percentage rollout: enabled if `Math.random() <= weight` (param `weight`).
- `DarkLaunchStrategy` - `PonderationStrategy` constructed with a ratio.
- `ClientFilterStrategy` - enabled when context `clientHostName` is in param `grantedClients` (comma list).
- `WhiteListStrategy`, `BlackListStrategy` - subclasses of the client filter (allow/deny list).
- `ServerFilterStrategy` - same using `serverHostName` and `grantedServers`.

## Subfolders

- [el/](el/CLAUDE.md) - boolean expression strategy.
- [time/](time/CLAUDE.md) - release date and office hours strategies.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
