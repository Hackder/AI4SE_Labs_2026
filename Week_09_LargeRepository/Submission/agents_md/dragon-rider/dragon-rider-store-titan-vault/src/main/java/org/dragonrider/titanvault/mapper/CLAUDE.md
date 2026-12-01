# dragon-rider-store-titan-vault/src/main/java/org/dragonrider/titanvault/mapper

Parent: [../CLAUDE.md](../CLAUDE.md)

Mappers between domain objects and client `JsonDocument`s. Both serialize with the object's `toJson()`, add a `_class` field, and parse back using the JSON parsers from `dragon-rider-utils-json`. Null input maps to null.

- `FeatureTitanVaultMapper` (`FeatureMapper<JsonDocument>`): document id = feature uid; `_class` = `Feature` canonical name; reads via `FeatureJsonParser.parseFeature`; wraps failures in `FeatureAccessException`.
- `PropertyTitanVaultMapper` (`PropertyMapper<JsonDocument>`): document id = property name; `_class` = `Property` canonical name; reads via `PropertyJsonParser.parseProperty`.

No subfolders.
