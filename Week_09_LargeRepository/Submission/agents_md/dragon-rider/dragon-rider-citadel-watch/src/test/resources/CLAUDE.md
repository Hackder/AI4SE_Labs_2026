# dragon-rider/dragon-rider-citadel-watch/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Fixtures used by `DRAGONRIDERMBeanTest`. No subfolders.

- `applicationContext-dragon-rider-citadel-watch-test.xml` - Spring context: a Spring `MBeanExporter` (annotation-based `MetadataMBeanInfoAssembler` and `MetadataNamingStrategy`, autodetect), a `DragonRider` bean built from `test-dragon-rider-citadel-watch.xml` with `autocreate=false`, and component scanning of the MBean package so `DRAGONRIDERMBean` gets exported.
- `test-dragon-rider-citadel-watch.xml` - features definition: `citadelwatchEnabledFeature` (enabled), `citadelwatchDisabledFeature` (disabled), `citadelwatchFeatureWithAuth` (disabled, roles ROLE_USER and ROLE_ADMIN).
