# dragon-rider-store-rune-coffer/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders. Note: license headers wrap or comment out parts of these files as read.

- `dragon-rider.xml`: full sample config with features (`AwesomeFeature`, `first` with custom properties such as `ppint`, `digitValue` with fixed values, groups `GRP0`/`GRP1`, expression strategy on `forth`) and a top-level `<properties>` section (`a` to `g`). Loaded by the store tests (e.g. `InMemoryRelicVault` as the reference/default store).
- `test-raven-roostProvider.xml`: smaller `dragon-rider` features-only config (same feature/group set, no custom properties), for the RavenRoost-provider scenario.
- `raven-roost.xml`: RavenRoost cache-provider configuration (default cache and a cache named `BigMemory`), used by the RavenRoost caching provider in `FeatureCacheProviderRavenRoostTest`.
