# dragon-rider/dragon-rider-herald-hall/src/main/java/org/dragonrider/heraldhall/ansi

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.heraldhall.ansi`: ANSI colour output for the console. No subfolders.

- `AnsiConstants` - interface with the escape pieces `PREFIX` (`ESC[`), `SEPARATOR` (`;`), `POSTFIX` (`m`).
- `AnsiForegroundColor` - enum BLACK..WHITE with codes 30-37 (`getCode()`).
- `AnsiBackGroundColor` - enum BLACK..WHITE with codes 40-47.
- `AnsiTextAttribute` - enum CLEAR(0), BOLD(1), LIGHT(1), DARK(2), UNDERLINE(4), REVERSE(7), HIDDEN(8).
- `AnsiTerminal` - static utility (private constructor) implementing `AnsiConstants`. `setup(fg, bg, attr)` emits an escape sequence; `foreGroundColor`, `textAttribute`; `print(text[, os])` writes via jansi `AnsiConsole.out` on Windows and `System.out` otherwise (or when OS is null); colour helpers `white/yellow/red/cyan/green`; timestamped log lines `logInfo/logWarn/logError`.
- `package-info.java` - package javadoc.
