from app.models.domain import WorldState
from app.services.isaac_connector import IsaacSimConnector
from typing import List

class RealExecutor:
    """Execute tasks in Isaac Sim"""
    
    def __init__(self, world: WorldState):
        self.world = world
        self.isaac = IsaacSimConnector()
    
    def execute(self, steps: List[str]) -> WorldState:
        """Execute command steps in Isaac Sim"""
        for step in steps:
            try:
                if step.startswith("move_to("):
                    location = step.split("(", 1)[1].rstrip(")")
                    target = self._parse_location(location)
                    self.isaac.move_to(target)
                    self.world.robot_location = location
                
                elif step.startswith("pick("):
                    obj = step.split("(", 1)[1].rstrip(")")
                    self.isaac.pick(obj)
                    self.world.holding = obj
                    self.world.object_locations.pop(obj, None)
                
                elif step.startswith("place("):
                    location = step.split("(", 1)[1].rstrip(")")
                    target = self._parse_location(location)
                    self.isaac.place(target)
                    obj = self.world.holding
                    if obj:
                        self.world.object_locations[obj] = location
                    self.world.holding = None
                    self.world.robot_location = location
            
            except Exception as e:
                # Log error and continue
                print(f"Error executing step {step}: {e}")
        
        return self.world
    
    @staticmethod
    def _parse_location(location_str: str) -> List[float]:
        """Parse location string to coordinates"""
        # Example: "bin_a" -> [0.5, 0.0, 0.2]
        locations = {
            "bin_a": [0.5, 0.0, 0.2],
            "bin_b": [0.5, 0.5, 0.2],
            "home": [0.0, 0.0, 0.2],
        }
        return locations.get(location_str, [0.0, 0.0, 0.0])