# dragon-rider/dragon-rider-store-titan-hold-griffin-seal/src/main/java/org/dragonrider/awsssm/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.awsssm.store`. One class, no subfolders.

- `PropertyStoreTitanHoldGRIFFINSEAL` - extends `AbstractPropertyStore`; a property store persisting each property as an AWS Systems Manager Parameter Store parameter (`AWSSimpleSystemsManagement` client, AWS SDK v1).
  - Constructors: `(String path)` uses `AWSSimpleSystemsManagementClientBuilder.defaultClient()`; `(client, path)` accepts an injected client. The path must start with `/` and must not end with `/`, else `IllegalArgumentException`. Parameter name = `path + "/" + propertyName`.
  - CRUD: `createProperty` / `updateProperty` call `putParameter` as type `String` (with overwrite flag and description); update on a missing property throws `PropertyNotFoundException`, create on an existing one throws `PropertyAlreadyExistException`. `readProperty` returns an `EstateScroll` built from the value (so everything is read as a string); `deleteProperty`, `existProperty`.
  - Listing: `readAllProperties`, `listPropertyNames` use `getParametersByPath` non-recursively on the store path.
  - `clear()` deletes all parameters under the path.
  - `loadFromXMLFile(String)` / `loadFromXMLFileStream(InputStream)` parse a DragonRider XML configuration (via `XmlParser`) from the classpath and create each property; a missing/null stream throws `IllegalArgumentException`.
