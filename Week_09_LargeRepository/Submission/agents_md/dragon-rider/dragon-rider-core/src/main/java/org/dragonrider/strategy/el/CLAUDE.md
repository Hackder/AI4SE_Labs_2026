# dragon-rider-core/src/main/java/org/dragonrider/strategy/el

Package `org.dragonrider.strategy.el`: toggle doctrine evaluating a boolean expression over other features.

## Classes

- `ExpressionFlipStrategy` - extends `RevolvingDoctrine`; init param `expression`; parses it once and evaluates against the enabled state of referenced features.
- `ExpressionParser` - `parseExpression(String)` builds an `ExpressionNode` tree (handles brackets).
- `ExpressionNode` - tree node (value or operator with sub nodes); `evalue(Map<String, Boolean>)`.
- `ExpressionOperator` - enum `OR` (`|`), `AND` (`&`), `NOT` (`!`).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
