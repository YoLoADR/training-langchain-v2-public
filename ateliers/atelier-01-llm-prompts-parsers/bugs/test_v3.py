"""Bug v3 test — Pas de system prompt (human au lieu de system).

Le matching prompt doit utiliser un message system, pas human.
Ce test vérifie que get_matching_prompt() contient bien un message system.
"""

import pytest


class TestBugV3:
    """Bug v3 : le matching prompt doit avoir un message system."""

    def test_matching_prompt_has_system_message(self):
        """get_matching_prompt() doit contenir un message SystemMessagePromptTemplate."""
        from hirekit.llm.prompts import get_matching_prompt
        from langchain_core.prompts.chat import SystemMessagePromptTemplate

        prompt = get_matching_prompt()
        has_system = any(isinstance(m, SystemMessagePromptTemplate) for m in prompt.messages)
        assert has_system, "Le prompt doit avoir au moins 1 SystemMessagePromptTemplate"

    def test_matching_prompt_has_human_message(self):
        """get_matching_prompt() doit aussi contenir un message HumanMessagePromptTemplate."""
        from hirekit.llm.prompts import get_matching_prompt
        from langchain_core.prompts.chat import HumanMessagePromptTemplate

        prompt = get_matching_prompt()
        has_human = any(isinstance(m, HumanMessagePromptTemplate) for m in prompt.messages)
        assert has_human, "Le prompt doit avoir au moins 1 HumanMessagePromptTemplate"

    def test_matching_prompt_system_is_first(self):
        """Le message system doit être le premier message."""
        from hirekit.llm.prompts import get_matching_prompt
        from langchain_core.prompts.chat import SystemMessagePromptTemplate

        prompt = get_matching_prompt()
        assert isinstance(prompt.messages[0], SystemMessagePromptTemplate), (
            "Le premier message doit être un SystemMessagePromptTemplate"
        )
