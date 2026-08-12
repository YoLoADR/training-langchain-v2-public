# TODOs — Refonte Atelier 06 Deep Agents

> Légende : `[ ]` à faire · `[~]` en cours · `[x]` fait + preuve · `❌` bloqué
> Tâche isolée sur branche `atelier-06-deep-agents-refonte`.

## Phase 0 — Sauvegarder le plan

- [x] 0.1 Créer .agent/tasks/atelier-06-deep-agents-refonte/PLAN.md
- [x] 0.2 Rédiger todos.md (ce fichier)
- [x] 0.3 Rédiger insights.md (journal initial)

## Phase 1 — Corriger la numérotation (7 fichiers)

- [x] 1.1 exercice.py (lignes 3, 17) — "Atelier 05" → "Atelier 06", "atelier-05-deep-agents" → "atelier-06-deep-agents"
- [x] 1.2 solution.py (ligne 3) — "Atelier 05" → "Atelier 06"
- [x] 1.3 check_1.py (ligne 1) — "Atelier 05" → "Atelier 06"
- [x] 1.4 check_final.py (ligne 1) — "Atelier 05" → "Atelier 06"
- [x] 1.5 .claude/CLAUDE.md (ligne 1) — "Atelier 05" → "Atelier 06"
- [x] 1.6 GUIDE-ELEVE.md (12 occurrences) — "Atelier 05" → "Atelier 06", "atelier-05-deep-agents" → "atelier-06-deep-agents"
- [x] 1.7 .claude/CLAUDE.md — Hors-périmètre (AT06) → (AT07/AT08) pour cohérence
- [x] 1.8 GUIDE-ELEVE.md — "Pont avec AT06" → "Pont avec AT07"

## Phase 2 — Réécrire exercice.py

- [x] 2.1 TODO 1 — Créer le Deep Agent (get_deep_agent)
- [x] 2.2 TODO 2 — Simuler 3 conversations (run_deep_turn avec 3 contextes)
- [x] 2.3 TODO 3 — Mini-lab: explorer le chargement dynamique des skills (4 contextes)
- [x] 2.4 TODO 4 — Explorer build_context_prompt (5 combinaisons)
- [x] 2.5 TODO 5 (Bonus) — Explorer HarnessProfile

## Phase 3 — Mettre à jour solution.py

- [x] 3.1 Version décommentée du nouvel exercice.py

## Phase 4 — Mettre à jour GUIDE-ELEVE.md

- [x] 4.1 Section "Étape 2" alignée sur les nouveaux TODOs 1 et 2
- [x] 4.2 Mini-lab lié au TODO 3 (avec question de réflexion)
- [x] 4.3 Tableau "Mesure-toi" mis à jour pour les 5 TODOs

## Phase 5 — Vérification

- [x] 5.1 pytest tests/unit/test_middleware.py — 31/32 passent (1 échec préexistant: test_3b accent "expérience")
- [x] 5.2 pytest tests/unit/test_skills.py — 16/16 passent
- [x] 5.3 pytest bugs/test_v1.py — 2/2 passent
- [x] 5.4 pytest bugs/test_v2.py — échec préexistant (deepagents API changed: create_harness_profile n'existe plus en v0.7.5)
- [x] 5.5 pytest bugs/test_v3.py — 2/2 passent
- [x] 5.6 Exercice validé de A à Z en tant qu'élève (TODOs 1-4 décommentés et exécutés avec clé API)

## Phase 6 — Git + documentation

- [x] 6.1 Commit des changements (47e2f59 + 8b46706)
- [x] 6.2 Mettre à jour insights.md avec le raisonnement complet
- [x] 6.3 Mettre à jour todos.md (statuts finaux)

## Phase 7 — Corrections de compatibilité deepagents v0.7.5

- [x] 7.1 middleware.py: AgentMiddleware au lieu de dict, wrap_model_call au lieu de before_model
- [x] 7.2 harness_profile.py: HarnessProfile au lieu de create_harness_profile, frozenset, anthropic: prefix
- [x] 7.3 recruiter_agent.py: with_config, context en paramètre, messages directs
- [x] 7.4 Validé: exercice.py tourne de A à Z avec clé API Anthropic

## Phase 8 — Validation complète en tant qu'élève

- [x] 8.1 Pré-vol: 4/4 checks OK (hirekit, deepagents, CVs, .env)
- [x] 8.2 Étape 1: 4 couches identifiées dans le code
- [x] 8.3 Checkpoint 1: 3/3 (questions cohérentes avec le code)
- [x] 8.4 TODO 1 (mini-lab): 4/4 skills chargés correctement
- [x] 8.5 TODO 2 (build_context_prompt): 5/5 combinaisons cohérentes
- [x] 8.6 TODO 3 (créer agent): CompiledStateGraph avec .invoke()
- [x] 8.7 TODO 4 (3 conversations): 3/3 réponses contextuelles (avec force_new_agent)
- [x] 8.8 Bug hunt: 3/3 patches détectés par les tests
- [x] 8.9 Checkpoint final: 5/5 (questions cohérentes avec le code)
- [x] 8.10 Tests unitaires: 36/37 (1 échec préexistant accent)
- [x] 8.11 Tests intégration: 3/3

## Phase 9 — Fix prompt caching

- [x] 9.1 Ajout paramètre force_new_agent à run_deep_turn et get_deep_agent
- [x] 9.2 exercice.py/solution.py: utilise force_new_agent=True dans TODO 4
- [x] 9.3 check_final.py: explication Q4 mise à jour