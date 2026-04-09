from omni.isaac.kit import SimulationApp
from omni.isaac.core import World
from omni.isaac.manipulators import SingleArm
from omni.isaac.manipulators.grippers import ParallelGripper
from omni.isaac.core.prims import RigidPrim
import numpy as np
from typing import Dict, List, Optional
from dataclasses import dataclass
from asyncio import Lock

@dataclass
class SimulationConfig:
    """Configuration for Isaac Sim simulation"""
    headless: bool = True
    render: bool = False
    physics_dt: float = 1.0 / 60.0
    rendering_dt: float = 1.0 / 60.0
    width: int = 1280
    height: int = 720

class IsaacSimConnector:
    """Singleton connector to Isaac Sim environment"""
    _instance = None
    _lock = Lock()
    
    def __new__(cls, config: Optional[SimulationConfig] = None):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self, config: Optional[SimulationConfig] = None):
        if self._initialized:
            return
        
        self.config = config or SimulationConfig()
        self.simulation_app = None
        self.world = None
        self.robot = None
        self.gripper = None
        self._initialize_sim()
        self._initialized = True
    
    def _initialize_sim(self):
        """Initialize Isaac Sim in headless mode"""
        # Create SimulationApp with headless configuration
        self.simulation_app = SimulationApp({
            "headless": self.config.headless,
            "render": self.config.render,
            "physics_dt": self.config.physics_dt,
            "rendering_dt": self.config.rendering_dt,
        })
        
        # Create world
        self.world = World(physics_dt=self.config.physics_dt)
        
        # Import robot model (example: UR10)
        self._load_robot()
    
    def _load_robot(self):
        """Load robot into simulation"""
        # Example: Loading Universal Robots UR10
        # You can replace with your robot model or asset
        from omni.isaac.core.robots import Robot
        
        # Load from Isaac Sim assets
        self.robot = self.world.scene.add(
            Robot(
                prim_path="/World/robot",
                name="ur10",
                usd_path="omniverse://localhost/NVIDIA/Assets/Isaac/2023.2/Isaac/Robots/UR10/ur10.usd"
            )
        )
        
        # Add gripper
        self.gripper = self.world.scene.add(
            ParallelGripper(
                end_effector_prim_path="/World/robot/tool0",
                joint_prim_names=["/World/robot/finger_joint"],
                joint_dof_indices=[0]
            )
        )
    
    def move_to(self, target_position: List[float], target_orientation: Optional[List[float]] = None):
        """Move robot to target position"""
        if self.robot is None:
            raise RuntimeError("Robot not initialized")
        
        # Target joint configuration (example for UR10)
        # In real implementation, use IK solver
        target_joint_positions = np.array(target_position)
        
        # Set target via inverse kinematics or joint targets
        self.robot.set_joint_positions(target_joint_positions)
        
        # Step simulation until target reached
        for _ in range(200):
            self.world.step(render=self.config.render)
    
    def pick(self, object_name: str):
        """Pick object with gripper"""
        if self.gripper is None:
            raise RuntimeError("Gripper not initialized")
        
        # Close gripper
        self.gripper.close()
        
        # Simulate grasping
        for _ in range(100):
            self.world.step(render=self.config.render)
    
    def place(self, target_location: List[float]):
        """Place object at target location"""
        if self.gripper is None:
            raise RuntimeError("Gripper not initialized")
        
        # Move to location
        self.move_to(target_location)
        
        # Release gripper
        self.gripper.open()
        
        for _ in range(100):
            self.world.step(render=self.config.render)
    
    def get_state(self) -> Dict:
        """Get current simulation state"""
        if self.robot is None:
            return {}
        
        return {
            "robot_position": self.robot.get_world_pose()[0].tolist(),
            "robot_orientation": self.robot.get_world_pose()[1].tolist(),
            "gripper_open": self.gripper.is_open() if self.gripper else None,
            "objects": self._get_scene_objects()
        }
    
    def _get_scene_objects(self) -> Dict:
        """Get positions of all scene objects"""
        objects = {}
        for prim in self.world.scene.get_rigid_prims():
            if "object" in prim.name:
                pos, ori = prim.get_world_pose()
                objects[prim.name] = {
                    "position": pos.tolist(),
                    "orientation": ori.tolist()
                }
        return objects
    
    def cleanup(self):
        """Clean up Isaac Sim resources"""
        if self.simulation_app:
            self.simulation_app.close()
            self.simulation_app = None