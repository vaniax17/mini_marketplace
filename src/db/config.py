from os import getenv
from dotenv import load_dotenv

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    load_dotenv()
    MONGO_URI = getenv("MONGO_URI")
    MONGO_DATABASE = getenv("MONGO_DATABASE")

settings = Settings()