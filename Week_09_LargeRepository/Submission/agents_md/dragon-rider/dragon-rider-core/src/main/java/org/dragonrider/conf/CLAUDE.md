# dragon-rider-core/src/main/java/org/dragonrider/conf

Package `org.dragonrider.conf`: XML configuration import/export (formats defined by the XSDs in `src/main/resources`).

## Classes

- `XmlParser` - final class; `parseConfigurationFile(InputStream)` returns an `XmlConfig`; parses `features`, `feature`, `feature-group`, `flipstrategy`, `properties` tags; exports with `exportFeatures`, `exportProperties`, `exportAll`; `escapeXML`.
- `XmlConfig` - holder of `Map<String, Feature>` and `Map<String, Property<?>>`.
- `XmlParserErrorHandler` - SAX `ErrorHandler`; throws on error/fatal, ignores warnings.

Used by `DragonRider`, `InMemoryRelicVault`, `InMemoryPropertyStore`.

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
