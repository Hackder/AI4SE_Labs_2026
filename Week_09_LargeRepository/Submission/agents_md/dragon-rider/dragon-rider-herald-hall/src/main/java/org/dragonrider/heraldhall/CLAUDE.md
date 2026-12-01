# dragon-rider/dragon-rider-herald-hall/src/main/java/org/dragonrider/heraldhall

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.heraldhall`: the interactive command line ("HeraldHall") for DragonRider.

## Classes
- `MainHeraldHall` - `main`: prints the banner, builds `DragonRiderHeraldHallProcessor("dragonrider-heraldhall-config.xml")`, then loops forever reading stdin, showing the prompt and calling `evaluate(line)`. A TODO notes a `-conf` option is not implemented.
- `DragonRiderHeraldHallProcessor` - command interpreter. Constructor loads a Spring XML context from the classpath, collects every `DragonRider` bean as an environment (bean name = env name) and, if a bean `AUTHORIZED_USERS` (Map user to password) exists, enables login checking. `evaluate(String)` dispatches differently when not connected (`help`/`?`, `list`/`ls`, `connect <env> [-u -p]`, `exit`/`quit`) or connected (`conf`, `features`, `properties`, `list`, `enable`/`disable -f`, `enableGroup`/`disableGroup -g`, `addToGroup`/`removeFromGroup`, `grant`/`revoke`, `enableAudit`/`disableAudit`, `update -p -v`, `quit` to disconnect, `exit`). Exposes `getCurrentEnv()` and `getCurrentDRAGONRIDER()`.
- `DragonRiderHeraldHallOptions` - commons-cli `Options` factories per command: connect (-u/--user, -p/--passwd), enableFeature (-f), enableGroup (-g), grant (-f, -r), addGroup (-f, -g), property (-p, -v).
- `DragonRiderHeraldHallDisplay` - static rendering: banner, prompt, help texts, and ASCII tables for environments, conf, properties and features, coloured through `AnsiTerminal`.
- `package-info.java` - package javadoc.

## Subfolders
- [ansi/](ansi/CLAUDE.md) - ANSI colour/attribute enums and `AnsiTerminal` output helper.
- [util/](util/CLAUDE.md) - OS detection (`OSUtil`, `OSSupported`).
