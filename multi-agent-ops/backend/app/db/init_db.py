from app.db.session import engine
from app.db.base import Base
from app.models.sql_models import Metric, Incident, AgentState, LogEntry, KnowledgeItem
from sqlalchemy import text
import asyncio
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("db_init")

async def init_db():
    logger.info("Creating database tables...")
    async with engine.begin() as conn:
        # Create all tables
        await conn.run_sync(Base.metadata.create_all)
        logger.info("Tables created.")
        
        # Enable TimescaleDB extension if available
        try:
            logger.info("Attempting to configure TimescaleDB...")
            await conn.execute(text("CREATE EXTENSION IF NOT EXISTS timescaledb CASCADE;"))
            
            # Convert metrics to hypertable
            await conn.execute(text("SELECT create_hypertable('metrics', 'timestamp', if_not_exists => TRUE);"))
            await conn.execute(text("SELECT create_hypertable('logs', 'timestamp', if_not_exists => TRUE);"))
            logger.info("TimescaleDB hypertables configured successfully.")
        except Exception as e:
            logger.warning(f"TimescaleDB setup skipped: {e}. (This is expected if not running on a TimescaleDB instance)")

if __name__ == "__main__":
    asyncio.run(init_db())
