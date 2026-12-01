# dragon-rider-store-guild-charter/src/main/java/org/dragonrider/commonsconf

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf package; two classes bridging DragonRider and Apache Commons Configuration (1.x).

- `PropertyStoreGuildCharter`: extends `AbstractPropertyStore`; a `PropertyStore` backed by any Commons `Configuration`. Supports exists/create/read/delete/list/readAll/clear; throws `IllegalStateException` if no configuration is set. Properties are written with `asString()` and read back as `EstateScroll` (string-valued) properties, so types and fixed values are not preserved. Has `getConfiguration`/`setConfiguration`.
- `DragonCharter`: extends Commons' `AbstractConfiguration`; the reverse direction, exposing a DragonRider `PropertyStore` (no-arg, or constructor argument, with a store getter/setter used by the tests) as a Commons `Configuration`. Implements `subset`, `getProperties(prefix)`, `containsKey`, `addProperty`, `setProperty` (updates the stored property), `clearProperty`, `clear`, `getProperty`, `getKeys(prefix)`, plus typed getters. `subset` copies matching properties into an `InMemoryPropertyStore`.
