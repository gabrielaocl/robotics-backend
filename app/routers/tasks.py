from fastapi import APIRouter

from app.models.schemas import RunTaskRequest, TaskResponse
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/run", response_model=TaskResponse)
def run_task(request: RunTaskRequest):
    task_id = TaskService.run_task(request.instruction, request.execution_mode)
    return {"task_id": task_id, "status": "completed", "execution_mode": request.execution_mode}