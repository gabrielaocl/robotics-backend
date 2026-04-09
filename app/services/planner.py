class Planner:
    @staticmethod
    def plan(instruction: str):
        text = instruction.lower()

        if "blue_cube" in text or "blue cube" in text:
            return [
                "move_to(bin_b)",
                "pick(blue_cube)",
                "move_to(bin_a)",
                "place(bin_a)",
            ]

        return [
            "move_to(bin_a)",
            "pick(red_cube)",
            "move_to(bin_b)",
            "place(bin_b)",
        ]