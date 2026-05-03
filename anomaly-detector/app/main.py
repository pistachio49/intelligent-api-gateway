import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from starlette.responses import Response

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize and start consumer here
    yield
    # Stop consumer here
    pass

app = FastAPI(
    title="Anomaly Detector Service",
    description="Detects anomalous traffic patterns from API Gateway logs.",
    version="0.1.0",
    lifespan=lifespan,
)

@app.get("/health")
async def health():
    return {"status": "UP", "service": "anomaly-detector"}
