"""Test bug v2 — HarnessProfile: write_todos non exclu."""

import pytest


def _get_profile(key: str = "claude-sonnet-4-6"):
    """Récupère le profile enregistré par register_recruiter_harness_profile."""
    from hirekit.deep_agent.harness_profile import register_recruiter_harness_profile

    register_recruiter_harness_profile()

    from deepagents.profiles.harness.harness_profiles import _HARNESS_PROFILES

    # Les clés peuvent être préfixées par provider (ex: "anthropic:claude-sonnet-4-6")
    # ou non. On cherche la clé exacte ou une clé qui se termine par le suffixe.
    if key in _HARNESS_PROFILES:
        return _HARNESS_PROFILES[key]
    for k in _HARNESS_PROFILES:
        if k.endswith(key):
            return _HARNESS_PROFILES[k]
    return None


def test_harness_profile_excludes_write_todos():
    """Le harness profile doit exclure write_todos des tools de l'agent."""
    profile = _get_profile()
    assert profile is not None, "Profile non enregistré"
    assert "write_todos" in profile.excluded_tools, (
        "write_todos doit être dans excluded_tools — sinon l'agent passe son temps "
        "à créer des todos au lieu de converser avec le candidat."
    )


def test_harness_profile_excludes_task_and_filesystem():
    """Le harness profile doit exclure task et les tools filesystem."""
    profile = _get_profile()
    assert profile is not None
    for tool in ["task", "ls", "read_file", "write_file", "edit_file", "glob", "grep", "execute"]:
        assert tool in profile.excluded_tools, (
            f"{tool} doit être exclu — un recruteur conversationnel n'a pas besoin du filesystem."
        )


def test_harness_profile_disables_general_purpose_subagent():
    """Le general-purpose subagent doit être désactivé."""
    profile = _get_profile()
    assert profile is not None
    assert profile.general_purpose_subagent is not None
    assert profile.general_purpose_subagent.enabled is False, (
        "Le general-purpose subagent doit être désactivé — on a notre propre screener."
    )
