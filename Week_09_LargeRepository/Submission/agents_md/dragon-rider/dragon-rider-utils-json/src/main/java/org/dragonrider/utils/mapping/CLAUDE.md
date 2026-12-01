# dragon-rider-utils-json/src/main/java/org/dragonrider/utils/mapping

Parent: [../CLAUDE.md](../CLAUDE.md)

Mappers that store each domain object as a JSON string. Each implements a core mapper interface with `String` as the store type; `toStore` returns `null` for a null bean, otherwise `bean.toJson()`; `fromStore` delegates to the matching parser in [../json/](../json/CLAUDE.md).

- `JsonStringFeatureMapper` (`FeatureMapper<String>`): uses `FeatureJsonParser.parseFeature`.
- `JsonStringPropertyMapper` (`PropertyMapper<String>`): uses `PropertyJsonParser.parseProperty`.
- `JsonStringEventMapper` (`EventMapper<String>`): uses `EventJsonParser.parseEvent`.

No subfolders.
