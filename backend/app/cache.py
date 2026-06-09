import json
import logging
import os
from typing import Any

import redis
from redis.exceptions import RedisError

logger = logging.getLogger("skyconnect")

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
CACHE_TTL_SECONDS = int(os.getenv("CACHE_TTL_SECONDS", "60"))

_redis_client: redis.Redis | None = None


def get_redis_client() -> redis.Redis:
    global _redis_client

    if _redis_client is None:
        _redis_client = redis.Redis.from_url(
            REDIS_URL,
            decode_responses=True,
            socket_connect_timeout=1,
            socket_timeout=1,
        )

    return _redis_client


def safe_get_json(key: str) -> Any | None:
    try:
        raw_value = get_redis_client().get(key)
        if raw_value is None:
            return None
        return json.loads(raw_value)
    except (RedisError, json.JSONDecodeError) as exc:
        logger.warning("Redis no disponible para GET %s: %s", key, exc)
        return None


def safe_set_json(key: str, value: Any, ttl_seconds: int | None = None) -> bool:
    try:
        get_redis_client().setex(
            key,
            ttl_seconds or CACHE_TTL_SECONDS,
            json.dumps(value),
        )
        return True
    except RedisError as exc:
        logger.warning("Redis no disponible para SET %s: %s", key, exc)
        return False


def flights_cache_key() -> str:
    return "skyconnect:flights:v1"


def routes_cache_key() -> str:
    return "skyconnect:routes:v1"


def aircraft_cache_key() -> str:
    return "skyconnect:aircraft:v1"