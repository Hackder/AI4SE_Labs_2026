# src/test/java/org/dragonrider/test/strategy/el/

Tests for the expression-based flip strategy and its boolean expression parser (main code in `org.dragonrider.strategy.el`, see [../../../../../../../main/java/CLAUDE.md](../../../../../../../main/java/CLAUDE.md)).

## Classes
- `ExpressionFlipStategyTest` (JUnit 4): enabling a feature through an expression over other features (`testExpression`, `testEnableB`, `testEnableC`, `testExplicitevaluate`); uses `test-expressionFlipStategy-ok.xml`.
- `ExpressionParserTest` (extends JUnit 3 `TestCase`): parser of the boolean expression language: blank expression, `A`, `!A`, `A | B`, `A & B`, operator priority, parentheses, `NOT` before parentheses.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
