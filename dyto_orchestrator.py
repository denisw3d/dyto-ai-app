from dyto_core.assistants.general import GeneralAssistant
from dyto_core.assistants.cycling import CyclingAssistant
from dyto_core.assistants.technology import TechnologyAssistant
from dyto_core.assistants.farming import FarmingAssistant


class DytoOrchestrator:
    """Routes messages to the appropriate assistant."""

    def __init__(self):
        self.general = GeneralAssistant()
        self.cycling = CyclingAssistant()
        self.technology = TechnologyAssistant()
        self.farming = FarmingAssistant()

    def respond(self, message, state=None):
        if not message or not message.strip():
            return "Hello! I am Dyto AI. How can I help you?"

        m = message.lower()

        cycling_keywords = [
            "bicycle", "bike", "cycling", "cyclist",
            "puncture", "flat tyre", "flat tire",
            "brake", "brakes", "gear", "gears",
            "derailleur", "chain"
        ]

        technology_keywords = [
            "python", "programming", "coding", "code",
            "computer", "laptop", "chromebook",
            "internet", "wifi", "network",
            "android", "application", "app", "software"
        ]

        farming_keywords = [
            "farm", "farming", "maize", "corn",
            "poultry", "chicken", "hens", "broiler",
            "soil", "fertilizer", "manure",
            "irrigation", "watering", "drought",
            "pest", "disease", "crop"
        ]

        if any(word in m for word in cycling_keywords):
            return self.cycling.respond(message, state)

        if any(word in m for word in technology_keywords):
            return self.technology.respond(message, state)

        if any(word in m for word in farming_keywords):
            return self.farming.respond(message, state)

        return self.general.respond(message, state)

