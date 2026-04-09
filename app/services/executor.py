from app.models.domain import WorldState


class MockExecutor:
    def __init__(self, world: WorldState):
        self.world = world

    def execute(self, steps):
        for step in steps:
            if step.startswith("move_to("):
                self.world.robot_location = step.split("(", 1)[1].rstrip(")")

            elif step.startswith("pick("):
                obj = step.split("(", 1)[1].rstrip(")")
                self.world.holding = obj
                self.world.object_locations.pop(obj, None)

            elif step.startswith("place("):
                loc = step.split("(", 1)[1].rstrip(")")
                obj = self.world.holding
                if obj is not None:
                    self.world.object_locations[obj] = loc
                self.world.holding = None
                self.world.robot_location = loc

        return self.world