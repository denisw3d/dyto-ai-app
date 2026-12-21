import re 
from dyto_core.assistants.general import GeneralAssistant
from dyto_core.assistants.cycling import CyclingAssistant
from dyto_core.assistants.technology import TechnologyAssistant
from dyto_core.assistants.farming import FarmingAssistant
from dyto_core.assistants.business import BusinessAssistant


class DytoOrchestrator:
    """Routes messages to the appropriate assistant."""

    def __init__(self):
        try:
            from dyto_core.intelligence.providers import GroqProvider
            self.general = GeneralAssistant(provider=GroqProvider())
        except (ImportError, ValueError):
            self.general = GeneralAssistant()

        self.cycling = CyclingAssistant()
        self.technology = TechnologyAssistant()
        self.farming = FarmingAssistant()
        self.business = BusinessAssistant()

    def respond(self, message, state=None):
        if not message or not message.strip():
            return "Hello! I am Dyto AI. How can I help you?"

        m = message.lower().strip()

        if (
            m.startswith("remember that ")
            or m.startswith("remember ")
            or "what do you remember about me" in m
            or m.startswith("forget that ")
            or m in ("forget everything", "forget all my memories")
 or m.startswith("update memory:")
        ):
            return self.general.respond(message, state)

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

        business_keywords = [
            "business", "marketing", "profit", "shop",
            "sales", "customer", "entrepreneur", "startup"
        ]

        if any(re.search(r"\b" + re.escape(word) + r"\b", m) for word in cycling_keywords):
            return self.cycling.respond(message, state)

        if any(re.search(r"\b" + re.escape(word) + r"\b", m) for word in technology_keywords):
            return self.technology.respond(message, state)

        if any(re.search(r"\b" + re.escape(word) + r"\b", m) for word in farming_keywords):
            return self.farming.respond(message, state)

        if any(re.search(r"\b" + re.escape(word) + r"\b", m) for word in business_keywords):
            return self.business.respond(message, state)

        return self.general.respond(message, state)




