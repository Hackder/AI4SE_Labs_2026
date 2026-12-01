# dragon-rider/dragon-rider-herald-hall/src/main/java/org/dragonrider/heraldhall/util

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.heraldhall.util`: OS detection. No subfolders.

- `OSSupported` - enum WINDOWS("win"), OS_X("mac"), UNIX("unix"), SOLARIS("solaris") with `getName()`.
- `OSUtil` - static `getCurrentOS()` that maps the `os.name` system property (contains win / mac / nix, nux, aix / sunos) to an `OSSupported`, cached; returns null if nothing matches. Used by `AnsiTerminal.print`.
- `package-info.java` - package javadoc.
