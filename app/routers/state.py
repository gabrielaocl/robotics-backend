from fastapi import APIRouter

from app.models.schemas import WorldStateResponse
from app.services.task_service import WORLD

router = APIRouter(tags=["state"])


@router.get("/world-state", response_model=WorldStateResponse)
def get_state():
    return WORLD