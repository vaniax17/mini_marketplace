import beanie
from motor.motor_asyncio import AsyncIOMotorClient

from src.db.config import settings


async def init_db() -> None:
    client = AsyncIOMotorClient(settings.MONGO_URI)
    db = client[settings.MONGO_DATABASE]
    await beanie.init_beanie(database=db, document_models=[])