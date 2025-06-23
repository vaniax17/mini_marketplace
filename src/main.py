from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from src.db.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan)



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)