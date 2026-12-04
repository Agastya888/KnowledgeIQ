import json
import hashlib

from redis.exceptions import RedisError

from app.database.redis_client import redis_client

CACHE_PREFIX = "knowledgeiq:chat:"
CACHE_TTL = 3600  # 1 hour


def generate_cache_key(query: str, top_k: int = 3):
    normalized_query = " ".join(query.lower().split())

    key_data = f"{normalized_query}:{top_k}"

    hashed_key = hashlib.sha256(
        key_data.encode("utf-8")
    ).hexdigest()

    return f"{CACHE_PREFIX}{hashed_key}"


def get_cached_response(query: str, top_k: int = 3):
    try:
        key = generate_cache_key(query, top_k)

        cached_data = redis_client.get(key)

        if cached_data:
            return json.loads(cached_data)

        return None

    except (RedisError, json.JSONDecodeError):
        return None


def set_cached_response(
    query: str,
    result: dict,
    top_k: int = 3
):
    try:
        key = generate_cache_key(query, top_k)

        redis_client.setex(
            key,
            CACHE_TTL,
            json.dumps(result)
        )

    except RedisError:
        pass


def clear_chat_cache():
    try:
        keys = list(
            redis_client.scan_iter(
                match=f"{CACHE_PREFIX}*"
            )
        )

        if keys:
            redis_client.delete(*keys)

    except RedisError:
        pass