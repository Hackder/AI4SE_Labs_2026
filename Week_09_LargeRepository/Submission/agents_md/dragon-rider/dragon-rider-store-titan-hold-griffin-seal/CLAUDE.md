# dragon-rider/dragon-rider-store-titan-hold-griffin-seal

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose
Maven module `org.dragon-rider:dragon-rider-store-titan-hold-griffin-seal` (jar, parent `dragon-rider-parent` 1.8.3): a DragonRider `PropertyStore` backed by AWS Systems Manager Parameter Store (package `org.dragonrider.awsssm.store`).

## Entry point
`org.dragonrider.awsssm.store.PropertyStoreTitanHoldGRIFFINSEAL(path)` or `(AWSSimpleSystemsManagement client, path)`; the path (e.g. `/Dev/dragonrider`) is the SSM prefix under which each property is a String parameter.

## Configuration
Uses the default AWS client builder (standard AWS credential/region resolution) unless a client is injected. Pom property `titan-hold.sdk.griffin-seal.version` = 1.11.505 for `com.amazonaws:aws-java-sdk-ssm`; `license.licenseResolver` points at `${project.baseUri}/../src/license`.

## Extension points
Inject a custom or mocked SSM client; extends `AbstractPropertyStore`; `loadFromXMLFile(Stream)` to seed from DragonRider XML.

## Sibling dependencies (pom)
- compile: `dragon-rider-core`, httpclient, aws-java-sdk-ssm.
- test: `dragon-rider-test`, junit, jcl-over-slf4j, logback-classic, mockito-core, spring-test.

## Subfolders
- [src/](src/CLAUDE.md) - `main` (1 class) and `test` (2 ignored test classes + XML fixture).
