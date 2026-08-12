# Plan détaillé — Refonte Atelier 05 Deep Agents

> Mapping concepts doc native `deepagents` → exercices pédagogiques.

## 1. Architecture cible de l'exercice

### 1.1 5 TODOs actifs (pattern Hypothèse → Expérience → Observation)

| # | Concept | Code attendu | Observation |
|---|---|---|---|
| 1 | `create_deep_agent` + tools natifs | `agent = get_deep_agent()` puis `print(type(agent))` + `hasattr(agent, 'invoke')` | Agent compilé avec `.invoke()` |
| 2 | `read_skill_for_context` (maison) | 4 contextes (qual_count=0,3,6,7) → `read_skill_for_context(ctx)` | Quel SKILL.md est chargé (première ligne) |
| 3 | `build_context_prompt` (maison) | Tableau 8 combinaisons (qual_count × is_closing × show_test) → sections présentes | Tableau 8 lignes |
| 4 | `run_deep_turn` avec LLM | 3 contextes (premier contact, qualif, closing) → `run_deep_turn()` | Réponse change selon le contexte |
| 5 | `HarnessProfile` | Lire `harness_profile.py`, lister `excluded_tools` | Comprendre pourquoi on exclut `write_todos` |

### 1.2 3 Bonus

| Bonus | Concept | Snippet | Observation |
|---|---|---|---|
| 1 | SubAgent `screener` | Lire `recruiter_agent.py`, identifier le subagent | Délégation via `task()` |
| 2 | `interrupt_on` HITL | `interrupt_on={"write_file": True}` (lecture + code commenté) | Pause avant écriture |
| 3 | `SummarizationMiddleware` | Lecture uniquement (référence guide) | Résumé auto après N messages |

## 2. Modifications techniques

### 2.1 `pyproject.toml` — ajouter `deepagents`

```toml
dependencies = [
    ...,
    "deepagents>=0.2.0",
    ...
]
```

### 2.2 `hirekit/deep_agent/harness_profile.py`

- Ajouter `claude-haiku-4-5` aux clés enregistrées
- Retirer `claude-sonnet-4-5` (déprécié)
- Remplacer `except ImportError: pass` par `raise RuntimeError(...)` (fail loudly)

### 2.3 `hirekit/deep_agent/recruiter_agent.py`

- Ajouter `use_native_skills: bool = False` à `get_deep_agent()` et `run_deep_turn()`
- Définir `SCREENER_SUBAGENT` (subagent de screening)
- Passer `subagents=[SCREENER_SUBAGENT]` à `create_deep_agent()`

### 2.4 Nouveaux bugs (3 patches + 3 tests + 3 explications)

| # | Concept | Patch | Test |
|---|---|---|---|
| v1 | Skills chargés — chemin cassé | Renommer `phase-first-contact` → `phase-first-contact.bak` | `read_skill_for_context` retourne vide pour qual_count=0 |
| v2 | HarnessProfile — `write_todos` non exclu | Retirer `"write_todos"` de `excluded_tools` | `"write_todos"` dans les tools de l'agent |
| v3 | SubAgent — description vide | `SCREENER_SUBAGENT["description"] = ""` | L'agent ne délègue jamais |

Format `_explanation.md` : `Symptôme / Cause / Fix` (sans `#` au début de chaque ligne).

## 3. Documents à créer/modifier

| Fichier | Action | Lignes estimées |
|---|---|---|
| `ateliers/atelier-05-deep-agents/exercice.py` | Réécriture | ~200 |
| `ateliers/atelier-05-deep-agents/solution.py` | Réécriture | ~200 |
| `ateliers/atelier-05-deep-agents/GUIDE-ELEVE.md` | Réécriture | ~500 |
| `ateliers/atelier-05-deep-agents/GUIDE-FORMATEUR.md` | Création | ~150 |
| `ateliers/atelier-05-deep-agents/checkpoints/check_1.py` | Mise à jour | ~80 |
| `ateliers/atelier-05-deep-agents/checkpoints/check_final.py` | Mise à jour | ~110 |
| `ateliers/atelier-05-deep-agents/.claude/CLAUDE.md` | Mise à jour | ~30 |
| `ateliers/atelier-05-deep-agents/.cursorrules` | Création | ~10 |
| `ateliers/atelier-05-deep-agents/bugs/v1.patch` + test + explanation | Nouveau | ~60 |
| `ateliers/atelier-05-deep-agents/bugs/v2.patch` + test + explanation | Nouveau | ~60 |
| `ateliers/atelier-05-deep-agents/bugs/v3.patch` + test + explanation | Nouveau | ~60 |
| `pyproject.toml` | Ajouter `deepagents` | +1 |
| `hirekit/deep_agent/harness_profile.py` | Mise à jour | ~60 |
| `hirekit/deep_agent/recruiter_agent.py` | Mise à jour | ~160 |
| `scripts/check_atelier_ready.sh` | Fix ligne 127 | ~1 |
| `PROGRAMME-LANGCHAIN.md` | Sync | ~20 |
| `README.md` | Sync table ateliers | ~5 |

## 4. Phases d'exécution

| Phase | Action | Commit |
|---|---|---|
| 0 | Sauvegarder plan (ce dossier) | `chore(at05): save plan + context + todos + scorecard` |
| 1 | pyproject.toml + harness_profile + recruiter_agent | `fix(deep_agent): add deepagents dep + haiku profile + screener subagent + native skills toggle` |
| 2 | Nouveaux bugs (3) | `feat(at05): new bug hunt aligned on native Deep Agents docs` |
| 3 | Réécrire exercice.py + solution.py | `feat(at05): rewrite exercice + solution with active exploration` |
| 4 | Réécrire GUIDE-ELEVE.md + créer GUIDE-FORMATEUR.md | `docs(at05): rewrite GUIDE-ELEVE + add GUIDE-FORMATEUR` |
| 5 | Mettre à jour checkpoints | `docs(at05): update checkpoints with native concepts` |
| 6 | Scope guards (.claude + .cursorrules) | `chore(at05): update scope guards` |
| 7 | Fix check_atelier_ready.sh | `fix(scripts): code_repo required from AT06 not AT05` |
| 8 | Sync docs parentes | `docs(sync): align PROGRAMME-LANGCHAIN + README on plan v3` |
| 9 | Validation | `chore: validation pass` |

## 5. Critères « c'est terminé » (SCORECARD)

- [ ] `deepagents` dans `pyproject.toml`
- [ ] `harness_profile.py` enregistre `claude-haiku-4-5` + `claude-sonnet-4-6` (pas `4-5`)
- [ ] `harness_profile.py` lève `RuntimeError` si `deepagents` manquant
- [ ] `recruiter_agent.py` accepte `use_native_skills: bool` + subagent `screener`
- [ ] 3 nouveaux bugs — `_explanation.md` non-commented
- [ ] `python ateliers/atelier-05-deep-agents/exercice.py` lance sans erreur après décommentage
- [ ] `python ateliers/atelier-05-deep-agents/solution.py` affiche 5 sections + bonus
- [ ] `pytest ateliers/atelier-05-deep-agents/bugs/ -v` : 3/3 verts
- [ ] `python checkpoints/check_1.py` → seuil 2/3 OK
- [ ] `python checkpoints/check_final.py` → seuil 3/5 OK
- [ ] `GUIDE-FORMATEUR.md` existe avec timing + vigilance + scoring
- [ ] `bash scripts/check_atelier_ready.sh 05` exit 0
- [ ] `pytest tests/unit/test_middleware.py tests/unit/test_skills.py -v` verts
- [ ] `ruff check` propre
- [ ] `PROGRAMME-LANGCHAIN.md` reconnaît AT05=Deep Agents
- [ ] 9+ commits atomiques + `insights.md` à jour