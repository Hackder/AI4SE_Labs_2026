# src/test/java/org/dragonrider/runeward

Tests for `org.dragonrider.runeward`. Parent: [../CLAUDE.md](../CLAUDE.md)

- `FeatureAdvisorTest` - Spring JUnit4 test (`SpringJUnit4ClassRunner`) autowiring `DragonRider`, `greeting.english` and `goodbye.french`; creates/disables `language-english` and `language-french` features around tests.
- `FeatureAdvisorBisTest` - contains an `@Ignore`d test expecting `IllegalArgumentException` for an invalid service definition; effectively disabled.

Subfolders:

- [cglib/](cglib/CLAUDE.md) - same flipping under CGLIB proxies (profile `cglib`).
- [tag/](tag/CLAUDE.md) - namespace tag and post-processor tests.
- [test/](test/CLAUDE.md) - fixtures and tests for the various `@Flip` scenarios.
