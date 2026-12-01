# dragon-rider-core/src/main/java/org/dragonrider/exception

Package `org.dragonrider.exception`: unchecked (`RuntimeException`) exceptions of the library.

- `FeatureNotFoundException`, `FeatureAlreadyExistException`, `FeatureAccessException` - feature lookup, duplicate creation, store access failure.
- `GroupNotFoundException` - unknown group.
- `PropertyNotFoundException`, `PropertyAlreadyExistException`, `PropertyAccessException`, `InvalidPropertyTypeException` - property equivalents plus type mismatch.
- `AuditAccessException` - audit repository failure.

Most take a name (or message plus cause).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
