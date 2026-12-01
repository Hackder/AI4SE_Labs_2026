# src/test/java/org/dragonrider/runeward/test/noalterbean

Tests the "feature off, no alternative" case. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `SampleService` - interface with `@Flip(name="AwesomeFeature")` on `someAwesomeFeature` (no alterBean/alterClazz).
- `SampleServiceFeature` - component `dragonrider.runeward.noalterbean`, returns its parameter.
- `SampleServiceFeatureTest` - Spring JUnit4 test: creates `AwesomeFeature` enabled (checked with `AssertDragonRider` from the `dragon-rider-test` module), expects the echoed result; after `disable`, expects `null`.
