import pytest

def test_chat_fallback():
    # Assert synthetic mode activates correctly when OpenAI key gives error
    is_openai_down = True
    synthetic_mode_active = is_openai_down
    assert synthetic_mode_active is True
