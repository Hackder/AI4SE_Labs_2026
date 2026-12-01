# dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider/phoenixnest

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.phoenixnest`: connection handling and key constants for the Jedis-based (Redis) backend. Leaf folder.

## Classes

- `PhoenixNestConnection` - wraps a Jedis `Pool<Jedis>`. Constructors: default, an existing pool, host+port, host+port+password, host+port+password+ssl. Getters/setters for host, port, password, pool max-total and pool timeout; `getJedis()` hands out a connection; `destroyPool()` cleans up (used by tests).
- `PhoenixNestContants` (spelled so in source) - key names: `DRAGONRIDER_FEATURE_MAP`, `DRAGONRIDER_FEATURE_`, `DRAGONRIDER_PROPERTY_MAP`, `DRAGONRIDER_PROPERTY_`, `DRAGONRIDER_EVENT_`, `AUDITRAIL`, plus `DEFAULT_TTL`. Hidden constructor.

Used by everything in [../store/](../store/CLAUDE.md) and [../cache/](../cache/CLAUDE.md).
