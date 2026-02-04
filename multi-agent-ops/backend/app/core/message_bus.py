import redis.asyncio as redis
import json
from typing import Any, Dict, Optional
import logging

logger = logging.getLogger(__name__)

class RedisMessageBus:
    """Redis-based message bus for inter-agent communication"""
    
    def __init__(self, redis_url: str = "redis://localhost:6379"):
        self.redis_url = redis_url
        self.redis_client: Optional[redis.Redis] = None
        self.pubsub = None
        
    async def connect(self):
        """Establish Redis connection"""
        self.redis_client = await redis.from_url(
            self.redis_url,
            encoding="utf-8",
            decode_responses=True
        )
        self.pubsub = self.redis_client.pubsub()
        logger.info("Redis MessageBus connected")
    
    async def disconnect(self):
        """Close Redis connection"""
        if self.pubsub:
            await self.pubsub.close()
        if self.redis_client:
            await self.redis_client.close()
        logger.info("Redis MessageBus disconnected")
    
    async def publish(self, channel: str, message: Dict[str, Any]):
        """Publish message to a channel"""
        if not self.redis_client:
            await self.connect()
        
        message_json = json.dumps(message)
        await self.redis_client.publish(channel, message_json)
        logger.debug(f"Published to {channel}: {message}")
    
    async def subscribe(self, *channels: str):
        """Subscribe to channels"""
        if not self.pubsub:
            await self.connect()
        
        await self.pubsub.subscribe(*channels)
        logger.info(f"Subscribed to channels: {channels}")
    
    async def listen(self):
        """Listen for messages"""
        if not self.pubsub:
            raise RuntimeError("Not subscribed to any channels")
        
        async for message in self.pubsub.listen():
            if message['type'] == 'message':
                try:
                    data = json.loads(message['data'])
                    yield {
                        'channel': message['channel'],
                        'data': data
                    }
                except json.JSONDecodeError:
                    logger.error(f"Failed to decode message: {message['data']}")
    
    async def set_state(self, key: str, value: Dict[str, Any], ttl: int = 3600):
        """Store agent state in Redis"""
        if not self.redis_client:
            await self.connect()
        
        await self.redis_client.setex(
            key,
            ttl,
            json.dumps(value)
        )
    
    async def get_state(self, key: str) -> Optional[Dict[str, Any]]:
        """Retrieve agent state from Redis"""
        if not self.redis_client:
            await self.connect()
        
        value = await self.redis_client.get(key)
        if value:
            return json.loads(value)
        return None
    
    async def acquire_lock(self, lock_name: str, timeout: int = 10) -> bool:
        """Acquire distributed lock"""
        if not self.redis_client:
            await self.connect()
        
        return await self.redis_client.set(
            f"lock:{lock_name}",
            "1",
            nx=True,
            ex=timeout
        )
    
    async def release_lock(self, lock_name: str):
        """Release distributed lock"""
        if not self.redis_client:
            await self.connect()
        
        await self.redis_client.delete(f"lock:{lock_name}")

# Global message bus instance
message_bus = RedisMessageBus()
