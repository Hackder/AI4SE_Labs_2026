# dragon-rider-utils-json/src/test/java/org/dragonrider/utils/json

Parent: [../CLAUDE.md](../CLAUDE.md)

JUnit 4 tests for the parsers in `org.dragonrider.utils.json`.

- `FeatureJsonParserTest`: builds features from the XML fixture via `DragonRider`, checks JSON marshal/unmarshal round trips (`testMarshaling`, `testArrays`, `testSerialisation`), `parseFlipStrategyAsJson` (success and error), invalid JSON and bad/empty feature arrays (expects `IllegalArgumentException`).
- `EventJsonParserTest`: event marshaling, arrays, serialization, invalid JSON and bad/empty event array cases.
- `PropertyJsonParserTest`: `parseProperty` for empty input, invalid JSON (`IllegalArgumentException`) and a full property (`testFull`).
- `CustomObjectMapperTest`: smoke test that `DragonRiderCustomObjectMapper` can be instantiated.

No subfolders.
