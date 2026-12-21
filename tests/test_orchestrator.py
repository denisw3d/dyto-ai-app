from dyto_core.orchestrator import DytoOrchestrator


def test_general_assistant_responds():
    dyto = DytoOrchestrator()
    response = dyto.respond("Hello")

    assert isinstance(response, str)
    assert len(response) > 0


def test_empty_message():
    dyto = DytoOrchestrator()
    response = dyto.respond("")

    assert isinstance(response, str)
    assert len(response) > 0


def test_cycling_question_routes_to_cycling_assistant():
    dyto = DytoOrchestrator()
    response = dyto.respond("How do I fix a bicycle puncture?")

    assert response.startswith("CYCLING:")


def test_general_question_routes_to_general_assistant():
    dyto = DytoOrchestrator()
    response = dyto.respond("Who created Dyto AI?")

    assert "Denis Muimi" in response
def test_technology_routes_correctly():
    dyto = DytoOrchestrator()
    response = dyto.respond("Help me with Python coding")
    assert response.startswith("TECHNOLOGY:")


def test_farming_routes_correctly():
    dyto = DytoOrchestrator()
    response = dyto.respond("How do I grow maize?")
    assert response.startswith("FARMING:")


def test_business_routes_correctly():
    dyto = DytoOrchestrator()
    response = dyto.respond("How can I improve my business marketing?")
    assert response.startswith("BUSINESS:")


def test_memory_command_not_stolen_by_cycling():
    orchestrator = DytoOrchestrator()
    state = {"mem": True}

    answer = orchestrator.respond(
        "remember I enjoy cycling", state
    )

    assert "I'll remember that" in answer
    assert state["personal_memories"][0]["fact"] == (
        "I enjoy cycling"
    )

def test_update_memory_command():
    orchestrator = DytoOrchestrator()
    state = {"mem": True}
    orchestrator.respond("remember I live in Nairobi", state)

    answer = orchestrator.respond(
        "update memory: I live in Nairobi -> I live in Mombasa",
        state,
    )

    assert "Memory updated" in answer
    assert state["personal_memories"][0]["fact"] == (
        "I live in Mombasa"
    )
