# Robotics Backend API

A FastAPI backend that orchestrates robotic task execution in Isaac Sim using a planner-executor architecture, enabling simulation-as-a-service for autonomous task workflows.

## Features

- **Task Planning**: Intelligent planning of robotic tasks based on natural language instructions
- **Dual Execution Modes**:
  - Mock mode: Simulates task execution without Isaac Sim
  - Real mode: Executes tasks in Isaac Sim simulation environment
- **REST API**: FastAPI-based endpoints for task execution and state monitoring
- **Auto-reload**: Development server with hot reload

## Setup

### Prerequisites

- Python 3.10+ (3.12 recommended for mock mode, 3.10 for Isaac Sim integration)
- Isaac Sim (optional, for real execution mode)

### Installation

1. Clone the repository
2. Create virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Isaac Sim Integration (Optional)

For real execution mode:

1. Install Isaac Sim from NVIDIA Omniverse Launcher
2. Install Isaac Sim Python packages:
   ```bash
   pip install isaacsim
   ```
3. Ensure Python 3.10 compatibility

## Running the Application

### Development Mode
```bash
python -m uvicorn app.core.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode
```bash
uvicorn app.core.main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

- `GET /` - Redirects to API documentation
- `GET /docs` - Interactive API documentation
- `GET /world-state` - Get current simulation state
- `POST /tasks/run` - Execute a robotic task

### Example Request

```json
{
  "instruction": "pick up the red cube",
  "execution_mode": "mock"
}
```

## Architecture

- **Planner**: Converts natural language instructions to executable steps
- **Executor**: Executes steps in simulation (mock or real)
- **State Management**: Tracks robot and object positions
- **API Layer**: RESTful interface for task orchestration

## Configuration

Environment variables:
- `ISAAC_HEADLESS=true` - Run Isaac Sim in headless mode
- `ISAAC_RENDER=false` - Disable rendering for performance