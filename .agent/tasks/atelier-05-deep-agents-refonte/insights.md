# Insights — Refonte Atelier 05 Deep Agents

## 2026-08-12 — Validation réelle en environnement étudiant

Contrairement à la session précédente (simulation dans /tmp/opencode), j'ai exécuté
réellement chaque commande du GUIDE-ELEVE dans le repo source, pas à pas, en
vérifiant chaque sortie.

### Séquence exécutée (GUIDE-ELEVE pas à pas)

1. **Pré-vol** (5 checks) : ✅ (import hirekit, .env clé API, import deep_agent,
   import deepagents, CVs présents)

2. **Étape 1 + Checkpoint 1** : 5/5 ✅

3. **Mini-lab 1** (4 contextes) : ✅
   - qual_count=0 → phase-first-contact
   - qual_count=3 → phase-qualification
   - qual_count=6 → phase-reformulation
   - qual_count=6 + is_closing=True → phase-closing

4. **Mini-lab 2** (8 combinaisons) : ✅ (toutes les sections correspondent au tableau)

5. **Étape 2 — Exercice complet** (5 TODOs + 3 bonus) : ✅
   - TODO 1 : CompiledStateGraph, .invoke=True, .with_config=True
   - TODO 2 : phase-first-contact, phase-qualification, phase-reformulation
   - TODO 3 : tableau 8 combinaisons
   - TODO 4 : agent maison ET natif créés
   - TODO 5 : 3 vraies réponses LLM :
     a) "Bonjour ! Je suis HireKit, votre assistant recrutement..."
     b) "Bonjour Nathan ! Excellent, 3 ans d'expérience en Python..."
     c) "Avec plaisir ! Pour vous proposer les opportunités les plus adaptées..."
   - Bonus 1-3 : SubAgent, interrupt_on, SummarizationMiddleware

6. **Bug Hunt** (cycle apply→fail→repair→pass) : ✅
   - Bug v1 : 3 failed → repair → 3 passed
   - Bug v2 : 1 failed → repair → 3 passed
   - Bug v3 : 2 failed → repair → 3 passed

7. **Checkpoint final** : 7/7 ✅

8. **Solution officielle** (python solution.py) : ✅ bout en bout

9. **Tests bugs sur code sain** : 9/9 verts ✅

10. **Syntaxe Python** : tous les fichiers compilent ✅

### Conclusion

L'atelier 05 Deep Agents est validé de bout en bout en exécution réelle (pas de
simulation). Tous les TODOs, mini-labs, bugs, checkpoints et bonus fonctionnent
comme attendu avec de vraies réponses du LLM.

## 2026-08-11 — Démarrage

### Contexte
- Branche isolée `atelier/05-deep-agents-rewrite` créée depuis `main`
- Dev parallèle travaille sur `atelier-06-deep-agents/` (branche inconnue, approche conservatrice)
- Décision utilisateur : AT05 = Deep Agents (alignement plan v3), tout synchroniser

### Décisions clés
1. **Isolation** : je travaille sur `atelier-05-deep-agents/` (tracked, commit 7247d73) — pas de collision avec le dev parallèle qui est sur `atelier-06-deep-agents/` (untracked)
2. **Numérotation** : AT05 = Deep Agents selon `fil-rouge-v3-sellkit-aligned/PLAN.md`
3. **Approche** : réécriture complète (exercice, solution, guide, bugs, checkpoints, scope guards) + corrections techniques (pyproject, harness_profile, recruiter_agent)
4. **Pas de renumérotation des dossiers** : `atelier-05-chatbot-code-review/` reste en place (le dev parallèle pourrait le renommer — j'évite la collision)

### trous identifiés (12)
Voir `context.md` section « 12 trous identifiés ».

### Phases exécutées (9 commits atomiques)

#### Phase 1 — Corrections techniques (commit 52ea55f)
- `pyproject.toml` : ajout `deepagents>=0.2.0` (était absent !)
- `harness_profile.py` : API réelle 0.7.5 (`HarnessProfile` dataclass + `GeneralPurposeSubagentProfile`)
- `harness_profile.py` : `claude-haiku-4-5` ajouté, `claude-sonnet-4-5` retiré, `raise RuntimeError` au lieu de `except: pass`
- `recruiter_agent.py` : `use_native_skills: bool` toggle + `SCREENER_SUBAGENT` + cache par mode
- `config.py` : `ANTHROPIC_MODEL` défaut → `claude-sonnet-4-6`

#### Phase 2 — Nouveaux bugs (commit 796a104)
- Bug v1 : Skills chemin cassé (`phase-first-contact.bak`)
- Bug v2 : HarnessProfile `write_todos` non exclu
- Bug v3 : SubAgent `screener` sans description
- Format `_explanation.md` : `Symptôme / Cause / Fix` (non commented-out)
- 9 tests (3 par bug), tous verts sur code sain

#### Phase 3 — Exercice + solution (commit 885af74)
- `exercice.py` : 5 TODOs actifs (pattern Hypothèse→Expérience→Observation)
  - TODO 1 — Créer le Deep Agent
  - TODO 2 — Mini-lab 4 contextes (qual_count=0,3,6,7)
  - TODO 3 — Multi-scénario 8 combinaisons
  - TODO 4 — Comparer maison vs natif
  - TODO 5 — Simuler 3 conversations
  - + 3 bonus (SubAgent, interrupt_on, SummarizationMiddleware)
- `solution.py` : runnable de bout en bout, 5 sections + 3 bonus
- `middleware.py` : `RecruitmentContextMiddleware(AgentMiddleware)` au lieu de dict
  (deepagents 0.7.5 attend un objet avec `.name`, pas un dict)
- `recruiter_agent.py` : `with_config()` au lieu de `withConfig()`

#### Phase 4 — Guide (commit 82883c1)
- `GUIDE-ELEVE.md` enrichi : 5 concepts natifs (SkillsMiddleware, SubAgent, MemoryMiddleware, interrupt_on, SummarizationMiddleware)
- `GUIDE-ELEVE.md` : mini-lab 2 (8 combinaisons), bugs mis à jour, quiz 12 questions
- `GUIDE-FORMATEUR.md` créé : timing 3h30, 6 points de vigilance, scripts de secours

#### Phase 5 — Checkpoints (commit 783fc22)
- `check_1.py` : 3 → 5 questions (+SkillsMiddleware, +SubAgent)
- `check_final.py` : 5 → 7 questions (+FilesystemMiddleware, +SubAgent description)

#### Phase 6 — Scope guards (commit 0a42452)
- `.claude/CLAUDE.md` : 7 concepts natifs au périmètre
- `.cursorrules` créé

#### Phase 7 — Fix script (commit 788822e)
- `check_atelier_ready.sh` : `code_repo` requis AT06+ (pas AT05)

#### Phase 8 — Sync docs (commit 43f9dd9)
- `PROGRAMME-LANGCHAIN.md` : 6 → 7 ateliers (AT05=Deep Agents, AT06=Chatbot, AT07=Eval)
- `README.md` : table des ateliers mise à jour
- `insights.md` parent : entrée 2026-08-11

#### Phase 9 — Validation
- `pytest ateliers/atelier-05-deep-agents/bugs/ -v` : 9/9 verts ✅
- `pytest tests/unit/test_middleware.py tests/unit/test_skills.py -v` : 31/32 verts (1 préexistant : `expérience` avec accent)
- `python solution.py` : tourne complètement, 5 sections + 3 bonus observables ✅
- `py_compile` de tous les fichiers : OK ✅

### Leçons apprises
1. **L'API `deepagents` évolue vite** : `create_harness_profile` n'existe plus en 0.7.5, remplacé par `HarnessProfile` dataclass. Toujours tester l'import avant d'écrire.
2. **Le middleware dict-style n'est plus supporté** : `create_deep_agent` attend un objet `AgentMiddleware` avec `.name`, pas un dict. Conversion nécessaire.
3. **`withConfig` → `with_config`** : l'API LangGraph a changé (snake_case).
4. **Les clés de `HarnessProfile` sont préfixées par provider** : `anthropic:claude-sonnet-4-6` mais on enregistre sans prefix → les 2 clés coexistent dans `_HARNESS_PROFILES`.
5. **Stash peut restaurer un état différent** : toujours vérifier le contenu après un `git stash pop`.

### État final
- Branche `feat/ateliers-08-09` : 11 commits (Phase 0 + 9 phases + 1 correction post-simulation)
- 25 fichiers touchés/créés
- Solution tourne sans clé API (TODOs 1, 4, 5 skip gracieusement)
- Solution tourne avec clé API (tous les TODOs affichent leurs résultats)

### Simulation élève en env isolé (/tmp/opencode/at05-student)

#### Bugs critiques découverts en jouant l'élève
1. **`run_deep_turn()` retournait toujours ''** : `_getType()` n'existe plus dans
   `langchain-core` récent. Le filtrage `hasattr(m, "_getType")` retournait `False`
   pour tous les messages → `ai_messages` vide → return "". Corrigé avec
   `isinstance(m, AIMessage)`.

2. **TODO 2 affichait `---` au lieu du nom du skill** : `first_line` prenait la
   première ligne du SKILL.md qui est `---` (séparateur YAML frontmatter).
   Corrigé en extrayant `name:` du frontmatter YAML.

3. **Patches v1/v2/v3 corrompus pour `git apply`** : Les patches faits à la main
   n'avaient pas la ligne `index` ni le newline final. `git apply` signalait
   "corrupt patch at line N". Corrigé en régénérant avec `git diff` (format
   diff --git avec index).

#### Validation complète
- `solution.py` : tourne de bout en bout avec vraies réponses LLM
  - TODO 5a : "Bonjour ! Je suis HireKit, votre assistant recrutement..."
  - TODO 5b : "Bonjour Nathan ! Excellent, 3 ans d'expérience en Python..."
  - TODO 5c : "Avec plaisir ! Pour vous proposer les opportunités..."
- 9/9 tests bugs verts sur code sain
- 3/3 patches cassent bien leurs tests (v1: 3 fail, v2: 1 fail, v3: 2 fail)
- Checkpoint 1 : 5/5
- Checkpoint final : 7/7

### Leçons apprises
1. **L'API `deepagents` évolue vite** : `create_harness_profile` n'existe plus en 0.7.5, remplacé par `HarnessProfile` dataclass. Toujours tester l'import avant d'écrire.
2. **Le middleware dict-style n'est plus supporté** : `create_deep_agent` attend un objet `AgentMiddleware` avec `.name`, pas un dict. Conversion nécessaire.
3. **`withConfig` → `with_config`** : l'API LangGraph a changé (snake_case).
4. **`_getType()` supprimé dans langchain-core récent** : utiliser `isinstance(m, AIMessage)` au lieu de `m._getType() == "ai"`.
5. **Les patches faits à la main sont fragiles** : toujours générer avec `git diff` pour avoir le format `index` que `git apply` accepte.
6. **Stash peut restaurer un état différent** : toujours vérifier le contenu après un `git stash pop`.
7. **La simulation élève en env isolé est indispensable** : 3 bugs critiques (réponse vide, frontmatter, patches corrompus) n'ont été découverts qu'en exécutant réellement l'exercice de bout en bout.