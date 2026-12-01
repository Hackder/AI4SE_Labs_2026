# dragon-rider-rune-ward (module root)

Maven module (`jar`) adding annotation-based feature flipping and Spring integration on top of the DragonRider core. Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose and entry points

- `@Flip` (`org.dragonrider.runeward`) marks interface methods or types; `FeatureAutoProxy` (bean `ff.autoproxy`) proxies beans whose interfaces carry it, and `FeatureAdvisor` (bean `ff.advisor`) decides per call whether to run the original, redirect to `alterBean` / `alterClazz`, or return `null`.
- `@DRAGONRIDERFeature` / `@DRAGONRIDERProperty` fields are injected by `AutowiredDRAGONRIDERBeanPostProcessor`.
- A Spring XML namespace (`http://www.dragon-rider.org/schema/springns`) offers a `dragon-rider` tag to create a `DragonRider` bean and a `property-placeholder` tag enabling `@dragonriderProperty{}` / `@dragonriderFeature{}` placeholders.

## Configuration

Enabled by component-scanning the packages (beans are `@Component`s) or declaring `ff.advisor` and `ff.autoproxy` beans in XML. Namespace registration is in `src/main/resources/META-INF` (`spring.handlers`, `spring.schemas`) with the XSD `springns-tags-1.4.xsd`. Tag attributes: `id`, `autocreate`, `fileName`, `authManager`, `storeProperty`, `storeFeature`, `auditRepository`.

## Extension points

Custom toggle strategies via `@Flip(toggledoctrine=...)` (a `ToggleDoctrine`, see test `ContextStrategy`), a `ToggleContext` supplied by parameter or DragonRider context (`ContextLocation`), and custom `Property` types.

## Dependencies (pom.xml)

Parent `org.dragon-rider:dragon-rider-parent:1.8.3`. Sibling: `dragon-rider-core` (compile; provides `DragonRider`, `Feature`, `Property`, stores) and `dragon-rider-test` (test scope). Third party: `slf4j-api`, `spring-context`; test scope `spring-test`, `spring-aspects`.

## Subfolders

- [src/](src/CLAUDE.md) - `main` (production code and resources) and `test` (Spring/JUnit4 tests and contexts).
