# dragon-rider-utils-json

Parent: [../CLAUDE.md](../CLAUDE.md)

**Purpose:** JSON serialization helpers for DragonRider features, properties and events: Jackson-based parsers plus ready-made mappers that store these objects as JSON strings. Jar module with parent `dragon-rider-parent` 1.8.3.

**Entry points:** `FeatureJsonParser`, `PropertyJsonParser`, `EventJsonParser` (static parse/array methods) in `org.dragonrider.utils.json`; `JsonStringFeatureMapper`, `JsonStringPropertyMapper`, `JsonStringEventMapper` in `org.dragonrider.utils.mapping`.

**Configuration:** none; `DragonRiderCustomObjectMapper` fixes its Jackson settings in code.

**Extension points:** the `*Mapper<String>` implementations are used by string/JSON-based stores; the goblin-vault store reuses `FeatureJsonParser`.

**Dependencies (pom.xml):** sibling `dragon-rider-core` (`${project.version}`), `jackson-databind`; test scope: sibling `dragon-rider-test`, junit (hamcrest-core excluded/handled in pom).

Subfolder:
- [src/](src/CLAUDE.md): main code and tests.
