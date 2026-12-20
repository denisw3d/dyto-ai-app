from dyto_core.memory import MemoryManager


def test_memory_categorization():
    assert MemoryManager.categorize(
        "My favourite project is Dyto AI"
    ) == "preference"


def test_duplicate_memory_prevention():
    state = {"mem": True}

    assert MemoryManager.remember(state, "I like cycling")
    assert MemoryManager.remember(state, " I LIKE CYCLING ")

    assert len(state["personal_memories"]) == 1


def test_relevant_memory_retrieval():
    state = {"mem": True}

    MemoryManager.remember(
        state, "My favourite project is Dyto AI"
    )
    MemoryManager.remember(
        state, "I enjoy cycling on weekends"
    )

    results = MemoryManager.get_relevant_memories(
        state, "What is my favourite project?"
    )

    assert "My favourite project is Dyto AI" in results
    assert "I enjoy cycling on weekends" not in results


def test_memory_can_be_deleted_when_disabled():
    state = {
        "mem": False,
        "personal_memories": ["I like cycling", "I enjoy reading"]
    }

    deleted = MemoryManager.forget(state, "cycling")

    assert deleted == 1
    assert state["personal_memories"] == ["I enjoy reading"]


def test_old_memory_format_is_supported():
    state = {
        "mem": True,
        "personal_memories": ["My favourite project is Dyto AI"]
    }

    results = MemoryManager.get_relevant_memories(
        state, "What is my favourite project?"
    )

    assert "My favourite project is Dyto AI" in results


def test_old_conversation_history_migrates():
    state = {
        "mem": True,
        "history": [
            {"q": "Hello", "a": "Hello there"}
        ]
    }

    history = MemoryManager.get_history(state)

    assert history[0] == {
        "role": "user", "content": "Hello"
    }
    assert history[1] == {
        "role": "assistant", "content": "Hello there"
    }


def test_memory_is_not_saved_when_disabled():
    state = {"mem": False}

    result = MemoryManager.remember(
        state, "I enjoy cycling"
    )

    assert result is False
    assert state.get("personal_memories", []) == []


def test_forget_all_memories():
    state = {"mem": True}

    MemoryManager.remember(state, "I enjoy cycling")
    MemoryManager.remember(state, "I love reading")

    deleted = MemoryManager.forget(state)

    assert deleted == 2
    assert state["personal_memories"] == []


def test_update_existing_memory():
    state = {"mem": True}

    MemoryManager.remember(
        state, "My goal is to become a software engineer"
    )

    updated = MemoryManager.update_memory(
        state,
        "My goal is to become a software engineer",
        "My goal is to become an AI engineer"
    )

    assert updated is True
    assert len(state["personal_memories"]) == 1
    assert state["personal_memories"][0]["fact"] == (
        "My goal is to become an AI engineer"
    )


def test_update_memory_when_disabled():
    state = {"mem": False}

    result = MemoryManager.update_memory(
        state, "Old goal", "New goal"
    )

    assert result is False

def test_update_memory_does_not_create_duplicate():
    state = {"mem": True}

    MemoryManager.remember(state, "I live in Nairobi")
    MemoryManager.remember(state, "I live in Mombasa")

    updated = MemoryManager.update_memory(
        state,
        "I live in Nairobi",
        "I live in Mombasa",
    )

    assert updated is True
    assert len(state["personal_memories"]) == 1
    assert state["personal_memories"][0]["fact"] == "I live in Mombasa"

def test_update_memory_preserves_category():
    state = {
        "mem": True,
        "personal_memories": [
            {"fact": "My goal is coding", "category": "goal"}
        ],
    }

    updated = MemoryManager.update_memory(
        state, "My goal is coding", "My goal is AI"
    )

    assert updated is True
    assert state["personal_memories"][0]["category"] == "goal"

def test_update_memory_old_string_format():
    state = {"mem": True, "personal_memories": ["I enjoy cycling"]}

    updated = MemoryManager.update_memory(
        state, "I enjoy cycling", "I enjoy road cycling"
    )

    assert updated is True
    assert state["personal_memories"][0]["fact"] == "I enjoy road cycling"

def test_update_memory_missing_fact():
    state = {"mem": True, "personal_memories": []}

    updated = MemoryManager.update_memory(
        state, "Missing fact", "New fact"
    )

    assert updated is False
    assert state["personal_memories"] == []
