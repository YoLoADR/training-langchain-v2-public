"""Test bug v1 — Skills chemin cassé (phase-first-contact renommé)."""

import pytest
from hirekit.deep_agent.middleware import RecruitmentContext, read_skill_for_context


def test_first_contact_skill_when_qual_count_0():
    """quand qual_count=0, le skill phase-first-contact doit être chargé (non vide)."""
    ctx = RecruitmentContext(qual_count=0, stage="new")
    skill = read_skill_for_context(ctx)
    assert skill != "", (
        "Le skill phase-first-contact est vide — le chemin est cassé. "
        f"Vérifie que .agent/skills/recruiter/phase-first-contact/SKILL.md existe."
    )
    assert "phase-first-contact" in skill or "Premier Contact" in skill, (
        f"Expected phase-first-contact, got: {skill[:100]}"
    )


def test_qualification_skill_when_qual_count_3():
    """quand qual_count=3, le skill phase-qualification doit être chargé."""
    ctx = RecruitmentContext(qual_count=3, stage="contacted")
    skill = read_skill_for_context(ctx)
    assert "phase-qualification" in skill or "Qualification" in skill, (
        f"Expected phase-qualification, got: {skill[:100]}"
    )


def test_all_phases_have_skills():
    """Toutes les phases doivent avoir un skill non vide."""
    contexts = [
        RecruitmentContext(qual_count=0, stage="new"),
        RecruitmentContext(qual_count=3, stage="contacted"),
        RecruitmentContext(qual_count=6, stage="contacted"),
        RecruitmentContext(qual_count=6, stage="interested", is_closing=True),
    ]
    for ctx in contexts:
        skill = read_skill_for_context(ctx)
        assert skill != "", f"Skill vide pour qual_count={ctx.qual_count}, stage={ctx.stage}"
