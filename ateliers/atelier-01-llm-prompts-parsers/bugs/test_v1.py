"""Bug v1 test — Temperature trop haute (0.9 au lieu de 0.1).

Le LLM avec temperature=0.9 produit des réponses non-déterministes.
Ce test vérifie que get_llm() utilise bien temperature=0.1 par défaut.
"""

import inspect
import pytest


class TestBugV1:
    """Bug v1 : temperature par défaut doit être 0.1 (déterministe)."""

    def test_get_llm_default_temperature_is_low(self):
        """get_llm() doit avoir temperature=0.1 comme défaut dans la signature."""
        from hirekit.llm.provider import get_llm

        sig = inspect.signature(get_llm)
        temp_param = sig.parameters.get("temperature")
        assert temp_param is not None, "get_llm doit avoir un paramètre temperature"
        assert temp_param.default == 0.1, f"Expected 0.1, got {temp_param.default}"

    def test_get_chat_model_default_temperature_is_low(self):
        """get_chat_model() doit utiliser temperature=0.1 par défaut."""
        from hirekit.llm.provider import get_chat_model

        sig = inspect.signature(get_chat_model)
        temp_param = sig.parameters.get("temperature")
        assert temp_param is not None, "get_chat_model doit avoir un paramètre temperature"
        assert temp_param.default == 0.1, f"Expected 0.1, got {temp_param.default}"

    def test_temperature_09_is_not_default(self):
        """temperature=0.9 ne doit pas être le défaut."""
        from hirekit.llm.provider import get_llm

        sig = inspect.signature(get_llm)
        temp_param = sig.parameters.get("temperature")
        assert temp_param.default != 0.9, "0.9 ne doit pas être le défaut"
