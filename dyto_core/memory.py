import re


class MemoryManager:
    """Manages Dyto AI conversation and intelligent personal memory."""

    CATEGORIES = {
        "preference": ["like", "love", "prefer", "favourite", "favorite"],
        "goal": ["goal", "dream", "aim", "plan", "hope", "ambition"],
        "project": ["project", "building", "developing", "startup", "business"],
    }

    STOP_WORDS = {
        "the", "and", "for", "that", "this", "with", "what",
        "when", "where", "which", "who", "how", "are", "was",
        "were", "have", "has", "had", "you", "your", "my",
        "our", "their", "from", "into", "about", "does", "did",
        "can", "could", "would", "should", "tell", "please"
    }

    @staticmethod
    def enabled(state):
        return state.get("mem", True) is True

    @staticmethod
    def normalize(text):
        return " ".join(str(text).split()).casefold()

    @classmethod
    def categorize(cls, fact):
        words = set(re.findall(r"[a-z]+", fact.casefold()))

        for category, keywords in cls.CATEGORIES.items():
            if words.intersection(keywords):
                return category

        return "personal"

    @classmethod
    def migrate_history(cls, state):
        if state.get("_memory_history_migrated"):
            return

        if "conversation_history" not in state:
            converted = []

            for item in state.get("history", [])[-20:]:
                if not isinstance(item, dict):
                    continue

                question = item.get("q")
                answer = item.get("a")

                if isinstance(question, str) and isinstance(answer, str):
                    converted.extend([
                        {"role": "user", "content": question},
                        {"role": "assistant", "content": answer}
                    ])

            state["conversation_history"] = converted[-40:]

        state["_memory_history_migrated"] = True

    @classmethod
    def get_history(cls, state):
        if not cls.enabled(state):
            return []

        cls.migrate_history(state)
        history = state.get("conversation_history", [])

        return [
            item for item in history[-20:]
            if isinstance(item, dict)
            and item.get("role") in ("user", "assistant")
            and isinstance(item.get("content"), str)
        ]

    @classmethod
    def save_turn(cls, state, question, answer):
        if not cls.enabled(state):
            return

        cls.migrate_history(state)

        history = state.setdefault("conversation_history", [])
        history.extend([
            {"role": "user", "content": question},
            {"role": "assistant", "content": answer}
        ])

        state["conversation_history"] = history[-40:]

    @classmethod
    def remember(cls, state, fact, category=None):
        if not cls.enabled(state) or not isinstance(fact, str):
            return False

        fact = " ".join(fact.split()).strip(" .")
        if not fact:
            return False

        memories = state.setdefault("personal_memories", [])
        normalized = cls.normalize(fact)

        for item in memories:
            existing = item.get("fact", "") if isinstance(item, dict) else item

            if isinstance(existing, str) and cls.normalize(existing) == normalized:
                return True

        category = category or cls.categorize(fact)

        memories.append({
            "fact": fact,
            "category": category,
        })

        state["personal_memories"] = memories[-100:]
        return True

    @classmethod
    def get_memories(cls, state):
        if not cls.enabled(state):
            return []

        result = []

        for item in state.get("personal_memories", []):
            fact = item.get("fact") if isinstance(item, dict) else item

            if isinstance(fact, str):
                result.append(fact)

        return result

    @classmethod
    def get_relevant_memories(cls, state, query, limit=5):
        if not cls.enabled(state) or not isinstance(query, str):
            return []

        query_words = {
            word for word in re.findall(r"[a-z0-9]+", query.casefold())
            if len(word) > 2 and word not in cls.STOP_WORDS
        }

        if not query_words:
            return []

        ranked = []

        for index, item in enumerate(state.get("personal_memories", [])):
            if isinstance(item, dict):
                fact = item.get("fact", "")
                category = item.get("category", "personal")
            else:
                fact = item
                category = cls.categorize(fact) if isinstance(fact, str) else "personal"

            if not isinstance(fact, str):
                continue

            fact_words = {
                word for word in re.findall(r"[a-z0-9]+", fact.casefold())
                if len(word) > 2 and word not in cls.STOP_WORDS
            }

            overlap = query_words.intersection(fact_words)

            if overlap:
                score = len(overlap) / len(query_words)
                ranked.append((score, index, fact))

        ranked.sort(key=lambda item: (-item[0], -item[1]))

        return [fact for score, index, fact in ranked[:limit]]

    @classmethod
    def forget(cls, state, fact=None):
        # Deletion remains available even when memory is switched off.
        memories = state.setdefault("personal_memories", [])

        if fact is None:
            count = len(memories)
            state["personal_memories"] = []
            return count

        if not isinstance(fact, str) or not fact.strip():
            return 0

        target = cls.normalize(fact)

        remaining = []

        for item in memories:
            existing = item.get("fact", "") if isinstance(item, dict) else item

            if not isinstance(existing, str) or target not in cls.normalize(existing):
                remaining.append(item)

        deleted = len(memories) - len(remaining)
        state["personal_memories"] = remaining

        return deleted



    @classmethod
    def update_memory(cls, state, old_fact, new_fact, category=None):
        if not cls.enabled(state):
            return False

        if not isinstance(old_fact, str) or not isinstance(new_fact, str):
            return False

        old_fact = " ".join(old_fact.split()).strip(" .")
        new_fact = " ".join(new_fact.split()).strip(" .")

        if not old_fact or not new_fact:
            return False

        memories = state.setdefault("personal_memories", [])
        target = cls.normalize(old_fact)

        for index, item in enumerate(memories):
            existing = item.get("fact", "") if isinstance(item, dict) else item

            if isinstance(existing, str) and cls.normalize(existing) == target:
                old_category = (
                    item.get("category", cls.categorize(existing))
                    if isinstance(item, dict)
                    else cls.categorize(existing)
                )

                new_target = cls.normalize(new_fact)
                for other_index, other in enumerate(memories):
                    if other_index == index:
                        continue
                    other_fact = other.get("fact", "") if isinstance(other, dict) else other
                    if isinstance(other_fact, str) and cls.normalize(other_fact) == new_target:
                        del memories[index]
                        return True

                memories[index] = {
                    "fact": new_fact,
                    "category": category or old_category or cls.categorize(new_fact),
                }
                return True

        return False
