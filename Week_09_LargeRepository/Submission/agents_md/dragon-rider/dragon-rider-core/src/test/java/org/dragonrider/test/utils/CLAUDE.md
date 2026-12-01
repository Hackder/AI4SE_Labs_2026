# src/test/java/org/dragonrider/test/utils/

Tests for `org.dragonrider.utils` and exceptions, plus JDBC test helpers.

## Tests
- `UtilTest`: `Util` assertions, string/class checks, collection helpers, key-by-value lookups.
- `MappingUtilsTest`: `MappingUtil` entity mapping, JSON mapping, instantiating invalid doctrines, custom properties, primitive mapping.
- `FeatureJsonMarshallTest` (implements `TestConstantsDragonRider`): JSON marshalling of `Feature` and strategies (e.g. office hour) via `JsonUtils`.
- `GenerationUtilTest`: generator utilities.
- `IOUtilsTest`: `IOUtil` resource resolution (OK/KO).
- `ExceptionsTest`: the exception classes (`FeatureAccessException`, `PropertyAccessException`, `AuditAccessException`, `FeatureNotFoundException`) and exception handling incl. interruption.

## Helpers (not tests)
- `JdbcTestHelper`: helper for building the HSQLDB test database.
- `SqlScriptRunner`: runs `.sql` scripts from test resources against a connection.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
