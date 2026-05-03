import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize and start consumer here
    yield
    # Stop consumer here
    pass


app = FastAPI(
    title="Log Analyser Service",
    description="LLM-powered traffic analysis and incident reporting.",
    version="0.1.0",
    lifespan=lifespan,
)

@app.get("/health")
async def health():
    return {"status": "UP", "service": "log-analyser"}
