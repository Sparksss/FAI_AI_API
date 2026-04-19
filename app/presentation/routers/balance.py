"""Balance router — stub endpoints, implemented in STEP 3."""

from fastapi import APIRouter

router = APIRouter()


@router.post("/balance/topup")
async def topup_balance():
    """Idempotent balance top-up (implemented in STEP 3)."""
    return {"message": "Top-up endpoint — STEP 3"}


@router.get("/balance")
async def get_balance():
    """Get current balance (implemented in STEP 3)."""
    return {"message": "Balance endpoint — STEP 3"}
