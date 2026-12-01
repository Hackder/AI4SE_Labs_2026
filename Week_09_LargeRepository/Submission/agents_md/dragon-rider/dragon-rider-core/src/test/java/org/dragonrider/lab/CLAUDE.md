# src/test/java/org/dragonrider/lab/

Experimental fixtures (no `@Test` methods) living in the test tree.

## Classes
- `ConditionalProperty<T>` (abstract, extends `Property<T>`): a property whose value depends on conditions.
- `PropertyEvaluationStrategy<T>`: interface for evaluating such a property.
- `PropertyExecutionContext`: context passed to the evaluation.
- `PropertyFeature` (extends `Property<Feature>`): a property holding a `Feature`.
- `RelicVaultOverPropertyStore` (extends `AbstractRelicVault`): a feature store implemented on top of a property store.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
