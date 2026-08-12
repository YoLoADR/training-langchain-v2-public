# Context — Refonte Atelier 05 Deep Agents

> Refonte de l'atelier Deep Agents pour aligner l'exercice sur la doc native `deepagents`
> et les concepts canoniques (SkillsMiddleware, FilesystemMiddleware, SubAgent,
> MemoryMiddleware, interrupt_on, SummarizationMiddleware).
> Créé le 2026-08-11. Tâche isolée sur branche `atelier/05-deep-agents-rewrite`.

## Goal

Réécrire `ateliers/atelier-05-deep-agents/` pour que l'élève :
1. Crée un vrai Deep Agent via `create_deep_agent()`
2. Explore les 4 couches (identité, AGENTS.md, SKILL.md, contextSchema) via mini-labs
3. Compare l'implémentation maison (`before_model` custom) vs native (`SkillsMiddleware`)
4. Manipule plusieurs scénarios (qual_count, is_closing, show_test_and_link) → curiosité
5. Comprendre `HarnessProfile`, `SubAgent`, `interrupt_on` via bonus

## Numérotation

Alignée sur `fil-rouge-v3-sellkit-aligned/PLAN.md` (la référence la plus récente) :
- **AT05 = Deep Agents** (J3 matin)
- AT06 = Chatbots + Telegram + CRM (J3 a.-m.)
- AT07 = Eval + Deploy + E2E (J4 matin)

Le dossier `ateliers/atelier-06-deep-agents/` (untracked, créé par un dev parallèle)
est **hors de mon périmètre** — je ne le touche pas. Je travaille sur
`ateliers/atelier-05-deep-agents/` (tracked, commit 7247d73).

## Conflit avec dev parallèle

Un dev parallèle travaille sur `atelier-06-deep-agents/` (branche inconnue). Il a une
approche conservatrice : garde la numérotation AT06, ne touche pas aux docs parentes,
ne modifie pas `pyproject.toml` ni `harness_profile.py`. **Je ne touche pas à ses fichiers.**

## Sources

| Source | Rôle |
|---|---|
| `slides-formation-langchain.md` (1448 lignes) | Support pédagogique — Chapitre 5 = Deep Agents = J3 matin = AT05 |
| `fil-rouge-v3-sellkit-aligned/PLAN.md` (264 lignes) | Plan de référence — 7 ateliers, AT05 = Deep Agents |
| https://reference.langchain.com/python/deepagents | Doc API canonique (create_deep_agent, SkillsMiddleware, etc.) |
| `hirekit/deep_agent/` | Implémentation actuelle (recruiter_agent, middleware, harness_profile) |
| `tests/unit/test_middleware.py` (197 lignes) | 9 combinaisons de build_context_prompt + 6 tests read_skill_for_context |
| `tests/integration/test_deep_agent.py` | Tests d'intégration avec LLM réel |

## 12 trous identifiés

1. `deepagents` absent de `pyproject.toml` → ImportError au 1er TODO
2. `claude-sonnet-4-5` déprécié dans `harness_profile.py` (défaut = `claude-sonnet-4-6`)
3. `claude-haiku-4-5` non enregistré dans `harness_profile.py`
4. `recruiter_agent.py:86` passe `subagents=[]` → aucun subagent
5. Header « Atelier 05 » déjà correct (mais chemins `atelier-05-deep-agents` OK)
6. Imports fantômes (`HumanMessage` ligne 22 jamais utilisé)
7. `bugs/v*_explanation.md` entièrement commented-out (chaque ligne `#`)
8. `GUIDE-FORMATEUR.md` absent (présent dans pre-training-rag/atelier-03)
9. 5 concepts natifs absents : SkillsMiddleware, FilesystemMiddleware, SubAgent, MemoryMiddleware, interrupt_on
10. Pas de comparaison maison vs natif
11. `check_atelier_ready.sh` ligne 127 impose `code_repo` pour AT05+ (faux si AT05 = Deep Agents)
12. Exercice = simple décommentage, pas d'exploration active

## Fichiers liés

- Plan détaillé : `PLAN.md` (ce dossier)
- Tâches : `todos.md` (ce dossier)
- Journal : `insights.md` (ce dossier)
- Critères de fin : `SCORECARD.md` (ce dossier)