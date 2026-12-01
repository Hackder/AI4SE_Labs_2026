# src/main/resources/META-INF

Spring namespace registration files. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `spring.schemas` - maps `http://www.dragon-rider.org/schema/springns/springns-tags-1.4.xsd` to the classpath file `springns-tags-1.4.xsd` (in the parent folder), so Spring validates the XSD offline.
- `spring.handlers` - maps namespace `http://www.dragon-rider.org/schema/springns` to `org.dragon-rider.spring.namespace.DragonRiderNameSpaceHandler` (written with a hyphen in `dragon-rider`, unlike the Java package `org.dragonrider` seen in the source tree).

Both are read by Spring's XML bean definition reader when a context uses the namespace.
