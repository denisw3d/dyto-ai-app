from dyto_core.memory import MemoryManager


class GeneralAssistant:
    """Dyto AI's general-purpose assistant."""

    def __init__(self, provider=None):
        self.provider = provider

    def respond(self, message, state=None):
        m = message.lower().strip()
        if state is None:
            state = {}

        if not m:
            return "Hello! How can I help you today?"

        # Explicit personal memory commands
        if m.startswith("remember that "):
            fact = message.strip()[14:].strip(" .")
            if MemoryManager.remember(state, fact):
                return "I'll remember that: " + fact
            return "Memory is switched off. Turn it on to save this fact."

        if m.startswith("remember "):
            fact = message.strip()[9:].strip(" .")
            if MemoryManager.remember(state, fact):
                return "I'll remember that: " + fact
            return "Memory is switched off. Turn it on to save this fact."

        if "what do you remember about me" in m:
            memories = MemoryManager.get_memories(state)
            if not memories:
                return "I don't have any saved personal memories available."
            return "Here is what I remember:\n" + "\n".join(
                "- " + fact for fact in memories
            )

        if m.startswith("forget that "):
            fact = message.strip()[12:].strip(" .")
            deleted = MemoryManager.forget(state, fact)
            return (
                "I've removed " + str(deleted) + " matching memory entries."
                if deleted else "I couldn't find a matching saved memory."
            )

        if m in ("forget everything", "forget all my memories"):
            deleted = MemoryManager.forget(state)
            return "Removed " + str(deleted) + " personal memories."

        if m.startswith("update memory:"):
            rest = message.split(":", 1)[1].strip()
            if "->" not in rest:
                return (
                    "Use: update memory: old fact -> new fact"
                )
            old_fact, new_fact = rest.split("->", 1)
            updated = MemoryManager.update_memory(
                state, old_fact.strip(), new_fact.strip()
            )
            if updated:
                return "Memory updated to: " + new_fact.strip()
            return "I could not find that memory to update."

        if "who created" in m or "who built" in m:
            return (
                "I was created by Denis Muimi, "
                "founder of Dyto AI and Dytø Atelier Group."
            )

        if "denis muimi" in m:
            return (
                "Denis Muimi is the founder of Dyto AI "
                "and Dytø Atelier Group."
            )

        if "hello" in m or m in ("hi", "hey"):
            return (
                "Hello! I am Dyto AI. "
                "I can help with farming, business, school, "
                "health, coding and technology."
            )

        if any(x in m for x in [
            "farm", "maize", "poultry", "chicken",
            "cow", "milk", "tomato", "onion",
            "fish", "tilapia", "crop"
        ]):
            return self._farming(m)

        if any(x in m for x in [
            "business", "marketing", "sell",
            "price", "profit", "money", "shop", "idea"
        ]):
            return self._business(m)

        if any(x in m for x in [
            "school", "math", "english", "essay",
            "science", "biology", "chemistry",
            "history", "exam"
        ]):
            return self._school(m)

        if any(x in m for x in [
            "health", "weight", "gym", "sleep",
            "stress", "food", "diet"
        ]):
            return self._health(m)

        if any(x in m for x in [
            "code", "python", "application", "website",
            "laptop", "wifi", "tech"
        ]):
            return self._technology(m)

        if self.provider is not None:
            try:
                history = MemoryManager.get_history(state)
                memories = MemoryManager.get_relevant_memories(state, message)

                system_prompt = (
                    "You are Dyto AI, a helpful general-purpose "
                    "assistant created by Denis Muimi. "
                    "Give clear, accurate, detailed and useful answers. "
                    "Use conversation history to understand follow-up "
                    "questions. Do not invent previous conversations. "
                    "Use saved personal memories only when relevant. "
                    "Never claim to remember information that is not "
                    "present in the supplied conversation or memories."
                )

                if memories:
                    system_prompt += (
                        "\n\nRelevant saved personal memories:\n"
                        + "\n".join("- " + fact for fact in memories)
                    )

                answer = self.provider.generate_response(
                    message,
                    system_prompt=system_prompt,
                    history=history
                )

                return answer

            except Exception:
                return (
                    "I'm having trouble reaching my AI service "
                    "right now. Please try again shortly."
                )

        return (
            "My AI service is not connected yet. "
            "Please try again later."
        )

    def _farming(self, m):
        return (
            "FARMING: I can help with maize, poultry, dairy, "
            "vegetables and fish farming. Tell me your type of "
            "farming and location so we can plan costs and profits."
        )

    def _business(self, m):
        return (
            "BUSINESS: I can help with business ideas, marketing, "
            "pricing and profit calculations. Tell me your budget "
            "and the business you want to start."
        )

    def _school(self, m):
        return (
            "SCHOOL: I can help with Mathematics, English, "
            "Kiswahili, Science and other subjects. "
            "Send me your question."
        )

    def _health(self, m):
        return (
            "HEALTH: I can provide general information about "
            "fitness, food, sleep and wellbeing. "
            "For medical concerns, consult a qualified professional."
        )

    def _technology(self, m):
        return (
            "TECHNOLOGY: I can help with Python, apps, websites, "
            "phones, laptops and troubleshooting. "
            "Describe the problem."
        )



