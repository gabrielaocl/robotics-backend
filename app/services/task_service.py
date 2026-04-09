from uuid import uuid4

from app.models.domain import WorldState
from app.services.executor import MockExecutor
from app.services.planner import Planner

# Try to import RealExecutor, fallback to MockExecutor
try:
    from app.services.real_executor import RealExecutor
    REAL_EXECUTOR_AVAILABLE = True
except ImportError:
    RealExecutor = MockExecutor
    REAL_EXECUTOR_AVAILABLE = False

TASKS = {}
WORLD = WorldState()


class TaskService:
    @staticmethod
    def run_task(instruction: str, execution_mode: str = "mock"):
        task_id = str(uuid4())
        steps = Planner.plan(instruction)
        
        # Choose executor based on mode and availability
        if execution_mode == "real" and REAL_EXECUTOR_AVAILABLE:
            executor = RealExecutor(WORLD)
        else:
            executor = MockExecutor(WORLD)
        
        result = executor.execute(steps)

        TASKS[task_id] = {
            "steps": steps,
            "result": result,
            "execution_mode": execution_mode,
        }

        return task_id