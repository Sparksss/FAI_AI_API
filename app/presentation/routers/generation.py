"""Generation router — stub endpoints, implemented in STEP 3."""

from fastapi import APIRouter

router = APIRouter()


@router.post("/generate", status_code=202)
async def generate_image():
    """Submit an image generation task (implemented in STEP 3)."""
    return {"message": "Generation endpoint — STEP 3"}


@router.get("/tasks/{task_id}")
async def get_task(task_id: str):
    """Get task status and result (implemented in STEP 3)."""
    return {"message": "Task status endpoint — STEP 3", "task_id": task_id}
