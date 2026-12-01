# dragon-rider-store-ember-forge/src/main/java/org/dragonrider/emberforge

Parent: [../CLAUDE.md](../CLAUDE.md)

Subfolders:
- [runecoffer/](runecoffer/CLAUDE.md): JSR-107 caching provider/manager adapters for an EmberForge node.
- [store/](store/CLAUDE.md): `RelicVaultEmberForge` and `PropertyStoreEmberForge`.

Classes:
- `DragonRiderCacheManagerEmberForge`: extends `DragonRiderRuneCofferManager`. Constructors start/accept an EmberForge node: no-arg (`Ignition.start()`), XML config file name, `EmberForgeConfiguration`, or an existing `EmberForge`. `initCachingProvider` installs an `EmberForgeCachingProviderImpl` (throws `IllegalStateException` if no node). Has `getEmberForge`/`setEmberForge`.
