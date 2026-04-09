from typing import Dict, Optional

from pydantic import BaseModel


class RunTaskRequest(BaseModel):
    instruction: str
    execution_mode: str = "mock"  # "mock" or "real"


class TaskResponse(BaseModel):
    task_id: str
    status: str
    execution_mode: str


class WorldStateResponse(BaseModel):
    robot_location: str
    holding: Optional[str]
    object_locations: Dict[str, str]