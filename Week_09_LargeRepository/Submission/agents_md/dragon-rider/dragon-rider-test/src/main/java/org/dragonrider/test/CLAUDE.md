# dragon-rider-test/src/main/java/org/dragonrider/test

Parent: [dragonrider/](../CLAUDE.md)

Root package of the reusable test support library.

Subfolders:
- [audit/](audit/CLAUDE.md): `EventRepositoryTestSupport` suite.
- [cache/](cache/CLAUDE.md): `AbstractCacheManagerJUnitTest` suite.
- [propertystore/](propertystore/CLAUDE.md): `PropertyStoreTestSupport` suite.
- [security/](security/CLAUDE.md): `DefaultAuthorisationManager` test double.
- [store/](store/CLAUDE.md): `RelicVaultTestSupport` suite.

Classes here:
- `TestsDragonRiderConstants`: shared constants (feature ids `first`, `second`, `third`, `forth`, `AwesomeFeature`, groups `GRP0`/`GRP1`, roles, `EXPECTED_FEATURES_NUMBERS = 5`, `TEST_FEATURES_FILE = "test-dragonrider-features.xml"`, etc.).
- `AssertDragonRider`: fluent assertion helper wrapping a `DragonRider` (`assertThatFeatureExist`, `...IsEnabled`, `...HasRole`, `...IsInGroup`, `assertThatStoreHasSize`, group/property/toggle-doctrine assertions, user-allowed checks); each returns `this`; `setPause` configures a wait.
- `package-info.java`: "Provide utilities for tests."
