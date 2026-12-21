from dyto_core.intelligence.providers import (
    AIProvider,
    LocalRuleProvider,
)

def test_local_provider_accepts_history():
    provider = LocalRuleProvider()
    answer = provider.generate_response(
        "Hello",
        system_prompt="Be helpful",
        history=[{"role": "user", "content": "Hi"}],
    )
    assert isinstance(answer, str)
    assert answer

def test_base_provider_accepts_history():
    provider = AIProvider()
    try:
        provider.generate_response(
            "Hello",
            history=[{"role": "user", "content": "Hi"}],
        )
    except NotImplementedError:
        pass
    else:
        raise AssertionError("Expected NotImplementedError")
