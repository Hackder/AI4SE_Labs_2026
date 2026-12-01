# dragon-rider/dragon-rider-citadel-watch/src/test/java/org/dragonrider/citadelwatch

Parent: [../CLAUDE.md](../CLAUDE.md)

Tests for package `org.dragonrider.citadelwatch`.

- `DRAGONRIDERMBeanTest` - Spring JUnit4 test (`@ContextConfiguration("classpath:applicationContext-dragonrider-citadelwatch-test.xml")`, a name that differs from the resource file on disk, `applicationContext-dragon-rider-citadel-watch-test.xml`) with an autowired `DragonRider`. Opens a JMX connector server/client on the platform MBean server in `setUp`, and calls the `org.dragonrider.citadelwatch:type=DRAGONRIDER` MBean remotely: reads `FeaturesStatus`, invokes `enableFeature`, `disableFeature`, `getPermissions`, `grantRoleOnFeature`, `removeAuthRoleFromFeature`, and checks state through `AssertDragonRider`. Also a default-initialisation check of `DRAGONRIDERMBean`.
- `SampleCITADELWATCH` - a `main` stub whose body is essentially commented-out sample MBean code; not a real test.

## Subfolders
- [client/](client/CLAUDE.md) - smoke tests for the client placeholder classes.
