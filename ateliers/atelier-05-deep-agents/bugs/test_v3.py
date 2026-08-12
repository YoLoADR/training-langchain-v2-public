"""Test bug v3 — SubAgent screener sans description (l'agent ne délègue jamais)."""

import pytest


def test_screener_subagent_has_description():
    """Le subagent screener doit avoir une description non vide."""
    from hirekit.deep_agent.recruiter_agent import SCREENER_SUBAGENT

    assert SCREENER_SUBAGENT["name"] == "screener", "Le nom doit être 'screener'"
    assert len(SCREENER_SUBAGENT["description"]) > 10, (
        "La description doit être non vide et explicite (>10 caractères) — "
        "sinon le main agent ne sait pas quand déléguer. "
        f"Got: '{SCREENER_SUBAGENT['description']}'"
    )
    assert (
        "CV" in SCREENER_SUBAGENT["description"] or "cv" in SCREENER_SUBAGENT["description"].lower()
    ), (
        "La description doit mentionner le CV pour que le main agent sache "
        "quand invoquer le screener."
    )


def test_screener_subagent_has_system_prompt():
    """Le subagent screener doit avoir un system_prompt."""
    from hirekit.deep_agent.recruiter_agent import SCREENER_SUBAGENT

    assert len(SCREENER_SUBAGENT["system_prompt"]) > 20, (
        "Le system_prompt doit être non vide et détaillé (>20 caractères) — "
        "c'est l'instruction que le subagent reçoit."
    )


def test_screener_subagent_is_valid_subagent():
    """Le subagent screener doit être un SubAgent valide pour deepagents."""
    from deepagents import SubAgent
    from hirekit.deep_agent.recruiter_agent import SCREENER_SUBAGENT

    # Valide que le dict peut être converti en SubAgent
    sa = SubAgent(**SCREENER_SUBAGENT)
    assert sa["name"] == "screener"
    assert sa["description"] != ""
    assert sa["system_prompt"] != ""
