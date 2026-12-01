# src/test/java/org/dragonrider/runeward/tag

Tests for the XML namespace tag and post-processor. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `DRAGONRIDERBeanPostProcessorTest` - plain JUnit: post-processor returns null for a null bean; loads the three `springctx-dragonridertags-*.xml` contexts (full tag, empty tag, tag with authorization manager) and asserts a `dragonrider` bean exists; checks `ContextLocation.valueOf("NONE")`.
- `package-info.java` - package docs only.
