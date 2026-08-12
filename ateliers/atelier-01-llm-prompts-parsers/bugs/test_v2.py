"""Bug v2 test — max_tokens=50 (réponse tronquée).

Le LLM avec max_tokens=50 tronque la réponse en plein milieu.
Ce test vérifie que get_llm() utilise bien max_tokens=1024 par défaut.
"""

import inspect
import pytest


class TestBugV2:
    """Bug v2 : max_tokens par défaut doit être 1024 (pas 50)."""

    def test_get_llm_default_max_tokens_is_reasonable(self):
        """get_llm() doit avoir max_tokens=1024 comme défaut dans la signature."""
        from hirekit.llm.provider import get_llm

        sig = inspect.signature(get_llm)
        max_tokens_param = sig.parameters.get("max_tokens")
        assert max_tokens_param is not None, "get_llm doit avoir un paramètre max_tokens"
        assert max_tokens_param.default >= 512, f"Expected >= 512, got {max_tokens_param.default}"

    def test_get_chat_model_default_max_tokens_is_reasonable(self):
        """get_chat_model() doit utiliser max_tokens=1024 par défaut."""
        from hirekit.llm.provider import get_chat_model

        sig = inspect.signature(get_chat_model)
        max_tokens_param = sig.parameters.get("max_tokens")
        assert max_tokens_param is not None, "get_chat_model doit avoir un paramètre max_tokens"
        assert max_tokens_param.default >= 512, f"Expected >= 512, got {max_tokens_param.default}"

    def test_max_tokens_50_is_not_default(self):
        """max_tokens=50 ne doit pas être le défaut."""
        from hirekit.llm.provider import get_llm

        sig = inspect.signature(get_llm)
        max_tokens_param = sig.parameters.get("max_tokens")
        assert max_tokens_param.default != 50, "50 ne doit pas être le défaut"
