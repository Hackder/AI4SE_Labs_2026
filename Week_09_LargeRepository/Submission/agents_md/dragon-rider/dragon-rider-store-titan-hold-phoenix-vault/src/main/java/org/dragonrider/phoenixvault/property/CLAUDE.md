# dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault/property

Package `org.dragonrider.phoenixvault.property`. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

## Classes
- `PropertyStorePhoenixVault` (public, extends `AbstractPropertyStore`) - property store on DynamoDB. Constructors: no-arg (default AWS client, table `dragonrider-properties`), with an `AmazonDynamoDB`, plus deprecated ones taking a table name. Implements exist, create (throws `PropertyAlreadyExistException`), update, read, delete, readAll, listPropertyNames, clear, `createSchema()` (creates the table only if missing). Its Javadoc shows the AWS CLI create-table JSON.
- `PropertyPhoenixVaultClient` (package-private, extends `PhoenixVaultClient<Property<?>>`) - table access: put/get/getAll via scan, `updateProperty`, `getAllNames`, `createTable` (hash key `name`), and `loadProperties` for billing mode, RCU/WCU and table name from the properties file.
- `PropertyPhoenixVaultMapper` (implements `PropertyMapper<Item>`) - converts `Property` to/from DynamoDB `Item` (name, currentValue, type, optional description, fixedValues string set).
