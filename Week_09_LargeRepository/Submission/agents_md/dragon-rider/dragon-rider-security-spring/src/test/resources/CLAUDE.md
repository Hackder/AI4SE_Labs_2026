# dragon-rider-security-spring/src/test/resources

Parent: [test/](../CLAUDE.md)

Test-classpath resources; no subfolders.

- `test-dragon-rider-security-spring.xml`: `<features>` definition with feature `first` (enabled, description, role `ROLE_USER`) and `third` (enabled, roles `X` and `Y`). The tests construct `DragonRider` from a file named `test-dragonrider-security-spring.xml` (no hyphen between dragon and rider), which differs from this file's name.
- `applicationContext-dragon-rider-security.xml`: Spring beans context defining a `dragon-rider` bean (`org.dragon-rider.DragonRider`) with an `InMemoryRelicVault` store and a `SpringSecurityAuthorisationManager`. `FlipSecurityTests2` references `*applicationContext-dragonrider-security.xml` (different spelling) and the class names in this file use `org.dragon-rider` package prefixes as written.
- `logback.xml`: console appender, root and `org.springframework` loggers at WARN.
