from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class WorldState:
    robot_location: str = "home"
    holding: Optional[str] = None
    object_locations: Dict[str, str] = field(
        default_factory=lambda: {
            "red_cube": "bin_a",
            "blue_cube": "bin_b",
        }
    )