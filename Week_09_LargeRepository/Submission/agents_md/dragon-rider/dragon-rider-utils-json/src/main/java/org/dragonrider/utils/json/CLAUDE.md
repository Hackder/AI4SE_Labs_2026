# dragon-rider-utils-json/src/main/java/org/dragonrider/utils/json

Parent: [../CLAUDE.md](../CLAUDE.md)

Jackson-based JSON parsers (static utility classes, private constructors) for core domain objects. `package-info.java` describes the package as a parser helping to parse features into JSON.

- `FeatureJsonParser`: `parseFeature`, `parseFeatureArray`, `featureArrayToJson`, `parsePermissions` (JSON to `Set<String>`, null in gives null), `parseFlipStrategyAsJson(uid, json)` and `parseFlipStrategy(uid, map)` returning a `ToggleDoctrine`; also parses custom properties.
- `PropertyJsonParser`: `parseProperty`, `parsePropertyArray`, `parsePropertyMap`; builds via `PropertyFactory` from name/value/type and applies `fixedValues`, rejecting a value not among them.
- `EventJsonParser`: `parseEvent`, `parseEventArray`, `eventArrayToJson`; unknown JSON keys become the event's custom keys.
- `DragonRiderCustomObjectMapper`: wraps a preconfigured Jackson `ObjectMapper` (single quotes and unquoted field names allowed, unknown properties and empty beans do not fail, date format `dd/MM/yyyy`).
- `package-info.java`: package documentation only.

Parse failures are raised as `IllegalArgumentException`. No subfolders.
