# dragon-rider-store-titan-hold-phoenix-vault

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose
Maven module (jar) that stores dragon-rider features and properties in **Amazon DynamoDB** ("phoenix vault" here), one table for features and one for properties, using the AWS Java SDK document API.

## Entry points
- `org.dragonrider.phoenixvault.feature.RelicVaultPhoenixVault` - feature store (extends `AbstractRelicVault`).
- `org.dragonrider.phoenixvault.property.PropertyStorePhoenixVault` - property store (extends `AbstractPropertyStore`).
Both accept an `AmazonDynamoDB` (or default to `AmazonDynamoDBClientBuilder.defaultClient()`) and create their table on construction if absent.

## Configuration
Optional classpath file `dragonrider-phoenixvault.properties` (read by `PhoenixVaultClient`) with keys `dragonrider.store.phoenixvault.{feature,property}.table.{name,billing,billing.rcu,billing.wcu}`; defaults are tables `dragonrider-features`/`dragonrider-properties`, PROVISIONED, 5 RCU/WCU. Sample CLI table definitions are in `src/main/config`.

## Extension points
Extend `PhoenixVaultClient<T>` for a new item type; swap mappers (`FeaturePhoenixVaultMapper`, `PropertyPhoenixVaultMapper`).

## Dependencies (pom.xml)
Parent `dragon-rider-parent` 1.8.3. Siblings: `dragon-rider-core`, `dragon-rider-utils-json` (compile), `dragon-rider-test` (test). External: `aws-java-sdk-dynamodb` 1.11.507 (property `titan-hold.sdk.phoenix-vault.version`), httpclient, slf4j-api, `localstack-utils` 0.1.18 (no test scope declared), junit, mockito-core, logback, spring-test.

## Contents
- `pom.xml`
- [src/](src/CLAUDE.md) - `main` (code, config JSON), `site` (Maven site), `test` (LocalStack ITs).
