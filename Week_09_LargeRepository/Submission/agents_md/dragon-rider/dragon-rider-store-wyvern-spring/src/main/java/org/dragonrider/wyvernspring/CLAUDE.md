# dragon-rider-store-wyvern-spring/src/main/java/org/dragonrider/wyvernspring

Root package `org.dragonrider.wyvernspring`. Parent: [../CLAUDE.md](../CLAUDE.md).

## Subfolders
- [store/](store/CLAUDE.md) - feature, property and event store implementations.

## Classes in this package
- `WyvernSpringConnection` - holds the connection to Elasticsearch: constructed with a `WyvernSpringConnectionMode`, an index name and URLs. Initialises a native node client, a transport client or a Jest HTTP client depending on mode (Jest is the default). Offers `execute(...)` and `search(...)` (with optional allowFailure) plus getters/setters.
- `WyvernSpringConnectionMode` - enum: `NATIVE_HERALDHALLENT`, `TRANSPORT_HERALDHALLENT`, `JEST_HERALDHALLENT`.
- `WyvernSpringQueryBuilder` - builds Jest `Search`/`Index`/`Delete`/`Flush` actions for features, properties and events (match queries on `uid`, `group`, etc.).
- `WyvernSpringConstants` - document type names: `feature`, `property`, `event`.
- `FeatureConverter` - Gson serializer/deserializer for `Feature` (uses `Feature.toJson()`; parses uid, enable, description, group, permissions, toggle doctrine, custom properties).
- `PropertyConverter` - Gson serializer/deserializer for `Property` (name, description, type, value, fixedValues via `PropertyFactory`).
