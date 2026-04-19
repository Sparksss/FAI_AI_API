"""Pydantic request schemas."""

from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    """POST /api/v1/generate body."""

    prompt: str = Field(..., min_length=1, max_length=2000, description="Image generation prompt")
    width: int = Field(default=1024, ge=256, le=2048, description="Image width in pixels")
    height: int = Field(default=1024, ge=256, le=2048, description="Image height in pixels")
    num_inference_steps: int = Field(default=28, ge=1, le=100, description="Number of diffusion steps")
    guidance_scale: float = Field(default=3.5, ge=0.0, le=20.0, description="Classifier-free guidance scale")


class TopUpRequest(BaseModel):
    """POST /api/v1/balance/topup body."""

    amount: float = Field(..., gt=0, description="Amount to add to balance")
    idempotency_key: str = Field(..., min_length=1, max_length=255, description="Unique key to prevent duplicate top-ups")
