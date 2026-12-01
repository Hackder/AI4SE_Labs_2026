# src/test/java/org/dragonrider/runeward/test/wholeclass

Type-level `@Flip` on an interface covering all its methods. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `WholeClassFlipping` - interface annotated `@Flip(name="language-french", alterBean="whole.french")` with `hello1` / `hello2`.
- `WholeClassFlippingEnglish` (`whole.english`) and `WholeClassFlippingFrench` (`whole.french`) - components returning "Hello"/"Big Ben" and "Francais"/"Tour eiffel".
- `WholeClassFlippingTest` - Spring JUnit4 test: English by default, French once `language-french` is enabled; disables it afterwards.
- `package-info.java` - package docs only.
