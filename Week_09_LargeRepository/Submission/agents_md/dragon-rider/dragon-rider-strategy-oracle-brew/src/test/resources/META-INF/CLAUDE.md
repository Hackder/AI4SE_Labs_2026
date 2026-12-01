# dragon-rider-strategy-oracle-brew/src/test/resources/META-INF

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder, one file:
- `kmodule.xml`: Drools KIE module descriptor (namespace `http://jboss.org/kie/6.0.0/kmodule`) declaring kbase `SampleDRAGONRIDEROracleBrewtrategy` with a single ksession named `dragon-riderOracleBrewStrategy`. `DragonRiderOracleBrewService.initFromBaseName` looks up this session name on the classpath KIE container; used by the `DragonRiderOracleBrewKBase*` tests.
