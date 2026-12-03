from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db.base import Base, engine
from app.models import note  # noqa: F401

from app.api import notes  # noqa: F401


@asynccontextmanager
async def lifespan(app):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(notes.router)


@app.get("/health")
def health():
    return {"status": "ok"}
