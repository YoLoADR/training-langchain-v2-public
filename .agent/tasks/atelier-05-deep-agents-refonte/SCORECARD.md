# Scorecard — Refonte Atelier 05 Deep Agents

## Critères de fin

### Technique
- [x] `deepagents` dans `pyproject.toml`
- [x] `harness_profile.py` enregistre `claude-haiku-4-5` + `claude-sonnet-4-6`
- [x] `harness_profile.py` lève `RuntimeError` si `deepagents` manquant
- [x] `recruiter_agent.py` accepte `use_native_skills: bool`
- [x] `recruiter_agent.py` définit `SCREENER_SUBAGENT` + le passe à `create_deep_agent()`
- [x] `scripts/check_atelier_ready.sh` ligne 127 corrigée (AT06+ pour code_repo)

### Exercice
- [x] `exercice.py` a 5 TODOs actifs (pas juste décommentage passif)
- [x] `exercice.py` inclut un mini-lab multi-scénario (tableau 8 lignes)
- [x] `exercice.py` compare maison vs natif (TODO 4 ou bonus)
- [x] `solution.py` est runnable de bout en bout
- [x] `solution.py` affiche 5 sections + bonus observables

### Bugs
- [x] 3 nouveaux bugs créés (v1 Skills, v2 HarnessProfile, v3 SubAgent)
- [x] `_explanation.md` au format `Symptôme / Cause / Fix` (pas commented-out)
- [x] `pytest bugs/ -v` : 9/9 verts (3 par bug)

### Docs
- [x] `GUIDE-ELEVE.md` header `Atelier 05 — Deep Agents`
- [x] `GUIDE-ELEVE.md` chemins `atelier-05-deep-agents`
- [x] `GUIDE-ELEVE.md` carnet de bord 7 concepts natifs
- [x] `GUIDE-ELEVE.md` 2 mini-labs + 3 bonus
- [x] `GUIDE-FORMATEUR.md` existe (timing + vigilance + scoring)
- [x] `checkpoints/check_1.py` header AT05 + nouvelles questions
- [x] `checkpoints/check_final.py` header AT05 + nouvelles questions
- [x] `.claude/CLAUDE.md` header AT05
- [x] `.cursorrules` créé

### Sync parentes
- [x] `PROGRAMME-LANGCHAIN.md` reconnaît AT05=Deep Agents, AT06=Chatbot, AT07=Eval
- [x] `README.md` table des ateliers alignée

### Validation (env étudiant isolé)
- [x] `python solution.py` tourne de bout en bout avec vraies réponses LLM
- [x] TODO 1 : `CompiledStateGraph` avec `.invoke: True`, `.with_config: True`
- [x] TODO 2 : affiche `phase-first-contact`, `phase-qualification`, `phase-reformulation` (plus de `---`)
- [x] TODO 3 : tableau 8 combinaisons avec sections
- [x] TODO 4 : agent maison ET natif créés
- [x] TODO 5 : 3 conversations avec vraies réponses du LLM (Bonjour ! / Bonjour Nathan ! / Avec plaisir !)
- [x] Bonus 1 : SubAgent screener affiché
- [x] Bonus 2 : interrupt_on
- [x] Bonus 3 : SummarizationMiddleware
- [x] `pytest bugs/ -v` : 9/9 verts sur code sain
- [x] `git apply v1.patch` : 3 tests échouent
- [x] `git apply v2.patch` : 1 test échoue
- [x] `git apply v3.patch` : 2 tests échouent
- [x] Checkpoint 1 : 5/5
- [x] Checkpoint final : 7/7

### Validation (tests automatisés)
- [ ] `bash scripts/check_atelier_ready.sh 05` exit 0 (non testé — dépend des données)
- [x] `pytest tests/unit/test_middleware.py tests/unit/test_skills.py -v` : 31/32 verts (1 préexistant)
- [ ] `ruff check` propre (ruff non installé)
- [x] 10+ commits atomiques (11 commits)
- [x] `insights.md` journalisé

## Score final

| Catégorie | Critères | Validés | Score |
|---|---|---|---|
| Technique | 6 | 6/6 | 100% |
| Exercice | 4 | 4/4 | 100% |
| Bugs | 3 | 3/3 | 100% |
| Docs | 8 | 8/8 | 100% |
| Sync | 2 | 2/2 | 100% |
| Validation env étudiant | 15 | 15/15 | 100% |
| Validation tests | 5 | 3/5 | 60% |
| **Total** | **43** | **41/43** | **95%** |

Seuil d'acceptation : ≥ 90% (39/43). **Validé (41/43 = 95%)**.