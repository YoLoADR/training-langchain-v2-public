# Bug v1 — Skills chemin cassé (phase-first-contact renommé)

## Symptôme

Quand l'élève lance l'exercice et crée un `RecruitmentContext(qual_count=0, stage="new")`,
`read_skill_for_context(ctx)` retourne une chaîne vide. Le middleware `before_model`
n'injecte donc aucun SKILL.md dans le system prompt. Le recruteur se comporte de façon
générique au lieu de recadrer le candidat hors sujet et de démarrer la qualification.

## Cause

La fonction `_read_skill()` dans `middleware.py` construit le chemin du SKILL.md en
ajoutant `.bak` au nom du dossier : `phase-first-contact.bak/SKILL.md` au lieu de
`phase-first-contact/SKILL.md`. Le fichier n'existe pas à ce chemin, donc la fonction
retourne `""`.

Ce type de bug simule un rename accidentel du dossier de skills (par exemple pendant
une migration ou un merge git qui a mal renuméroté les phases).

## Fix

Retirer le `.bak` du nom du dossier dans `_read_skill()` :

```python
# Avant (bug)
skill_path = AGENT_DIR / "skills" / "recruiter" / (skill_dir + ".bak") / "SKILL.md"

# Après (fix)
skill_path = AGENT_DIR / "skills" / "recruiter" / skill_dir / "SKILL.md"
```

## Vrai/Faux

1. Le bug est dans `_read_skill()`. V/F
2. Le bug affecte uniquement `qual_count=0`. V/F (affecte toutes les phases)
3. Le test `test_first_contact_skill_when_qual_count_0` détecte le bug. V/F