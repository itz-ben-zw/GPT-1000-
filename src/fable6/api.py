"""FABLE 6 HTTP API."""

from fastapi import FastAPI

from fable6 import __version__
from fable6.config import settings
from fable6.schemas import HealthResponse, ModelInfoResponse

app = FastAPI(
    title=settings.app_name,
    version=__version__,
    description="Research API for reproducible language-model experiments.",
)


@app.get("/health", response_model=HealthResponse, tags=["system"])
async def health() -> HealthResponse:
    """Liveness endpoint. Does not imply that a model is loaded."""
    return HealthResponse(version=__version__)


@app.get("/v1/model", response_model=ModelInfoResponse, tags=["model"])
async def model_info() -> ModelInfoResponse:
    """Report model readiness honestly; no backend is configured in the starter."""
    return ModelInfoResponse(
        model_configured=False,
        model_id=None,
        inference_ready=False,
        message="No inference backend configured. FABLE 6 is in foundation development.",
    )
