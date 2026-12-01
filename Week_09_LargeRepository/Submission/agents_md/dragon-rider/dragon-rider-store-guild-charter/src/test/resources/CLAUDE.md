# dragon-rider-store-guild-charter/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder; fixtures for the tests in `src/test/java`.

- `application.properties`: flat `a`..`g` key/value properties (`a=AMER`, `b=12`, ..., `g=DEBUG`), loaded as a `PropertiesConfiguration` by `PropertyStoreGuildCharterTest`.
- `dragon-rider-configuration.xml`: DragonRider XML with typed sample properties (`propInt`, `propLong`, `propBigDec`, `propList`, `name=Connor`, etc.); loaded into an `InMemoryPropertyStore` by `DragonCharterTest`.
- `dragon-rider-properties.xml`: DragonRider XML with properties `a`..`g` (`a` with fixed values, `e` with description `comment`, `g` a `PropertyLogLevel`); used by `GuildCharterWithPropertyStoreTest`.
