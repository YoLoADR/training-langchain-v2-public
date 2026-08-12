# TODOs — Refonte Atelier 05 Deep Agents

> Légende : `[ ]` à faire · `[~]` en cours · `[x]` fait + preuve · `❌` bloqué

## Phase 0 — Sauvegarder le plan

- [x] 0.1 Créer dossier `.agent/tasks/atelier-05-deep-agents-refonte/`
- [x] 0.2 Rédiger `context.md`
- [x] 0.3 Rédiger `PLAN.md`
- [x] 0.4 Rédiger `SCORECARD.md`
- [x] 0.5 Rédiger `todos.md` (ce fichier)
- [ ] 0.6 Commit `chore(at05): save plan + context + todos + scorecard`

## Phase 1 — Corrections techniques (pyproject + harness + recruiter)

- [ ] 1.1 Ajouter `deepagents>=0.2.0` dans `pyproject.toml`
- [ ] 1.2 `harness_profile.py` : ajouter `claude-haiku-4-5`, retirer `claude-sonnet-4-5`
- [ ] 1.3 `harness_profile.py` : remplacer `except ImportError: pass` par `raise RuntimeError`
- [ ] 1.4 `recruiter_agent.py` : ajouter `use_native_skills: bool` à `get_deep_agent()`
- [ ] 1.5 `recruiter_agent.py` : définir `SCREENER_SUBAGENT` + passer à `create_deep_agent()`
- [ ] 1.6 Commit `fix(deep_agent): add deepagents dep + haiku profile + screener subagent + native skills toggle`

## Phase 2 — Nouveaux bugs (3 patches + 3 tests + 3 explications)

- [ ] 2.1 Bug v1 — Skills chemin cassé (rename phase-first-contact → .bak)
- [ ] 2.2 Bug v2 — HarnessProfile write_todos non exclu
- [ ] 2.3 Bug v3 — SubAgent description vide
- [ ] 2.4 Commit `feat(at05): new bug hunt aligned on native Deep Agents docs`

## Phase 3 — Réécrire exercice.py + solution.py

- [ ] 3.1 Réécrire `exercice.py` (5 TODOs actifs + 3 bonus)
- [ ] 3.2 Réécrire `solution.py` (runnable de bout en bout)
- [ ] 3.3 Commit `feat(at05): rewrite exercice + solution with active exploration`

## Phase 4 — Réécrire GUIDE-ELEVE.md + créer GUIDE-FORMATEUR.md

- [ ] 4.1 Réécrire `GUIDE-ELEVE.md` (header, chemins, 7 concepts, 2 mini-labs, 3 bonus)
- [ ] 4.2 Créer `GUIDE-FORMATEUR.md` (timing, vigilance, scoring)
- [ ] 4.3 Commit `docs(at05): rewrite GUIDE-ELEVE + add GUIDE-FORMATEUR`

## Phase 5 — Mettre à jour checkpoints

- [ ] 5.1 `check_1.py` — header + 2 nouvelles questions (SkillsMiddleware, SubAgent)
- [ ] 5.2 `check_final.py` — header + 2 nouvelles questions
- [ ] 5.3 Commit `docs(at05): update checkpoints with native concepts`

## Phase 6 — Scope guards

- [ ] 6.1 `.claude/CLAUDE.md` — header AT05 + 7 concepts natifs
- [ ] 6.2 `.cursorrules` — créer (manquant)
- [ ] 6.3 Commit `chore(at05): update scope guards`

## Phase 7 — Fix check_atelier_ready.sh

- [ ] 7.1 Ligne 127 : `[ "${AT_NUM}" -ge "06" ]` (au lieu de `05`)
- [ ] 7.2 Commit `fix(scripts): code_repo required from AT06 not AT05`

## Phase 8 — Sync docs parentes

- [ ] 8.1 `PROGRAMME-LANGCHAIN.md` — AT05=Deep Agents, AT06=Chatbot, AT07=Eval
- [ ] 8.2 `README.md` — table des ateliers
- [ ] 8.3 Commit `docs(sync): align PROGRAMME-LANGCHAIN + README on plan v3`

## Phase 9 — Validation

- [ ] 9.1 `bash scripts/check_atelier_ready.sh 05`
- [ ] 9.2 `pytest ateliers/atelier-05-deep-agents/bugs/ -v`
- [ ] 9.3 `python ateliers/atelier-05-deep-agents/solution.py` (sections sans LLM)
- [ ] 9.4 `pytest tests/unit/test_middleware.py tests/unit/test_skills.py -v`
- [ ] 9.5 `ruff check hirekit/deep_agent/ ateliers/atelier-05-deep-agents/`
- [ ] 9.6 Commit `chore: validation pass`