class FarmingAssistant:
    """Dyto AI's farming specialist."""

    def respond(self, message, state=None):
        m = message.lower().strip()

        if not m:
            return "What farming question can I help you with?"

        if any(x in m for x in ["maize", "corn"]):
            return (
                "FARMING: I can help with maize planting, "
                "soil preparation, spacing and crop management."
            )

        if any(x in m for x in ["poultry", "chicken", "hens", "broiler"]):
            return (
                "FARMING: I can help with poultry housing, "
                "feeding, hygiene and flock management."
            )

        if any(x in m for x in ["soil", "fertilizer", "manure"]):
            return (
                "FARMING: Soil testing helps determine the "
                "right fertilizer and soil improvement methods."
            )

        if any(x in m for x in ["irrigation", "watering", "drought"]):
            return (
                "FARMING: I can help with irrigation planning, "
                "water conservation and drought management."
            )

        if any(x in m for x in ["pest", "disease", "crop"]):
            return (
                "FARMING: I can help identify common crop pests "
                "and diseases and discuss management options."
            )

        return (
            "FARMING: Please describe your farming question "
            "so I can assist you."
        )

