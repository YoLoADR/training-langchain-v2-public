# Insights — Refonte Atelier 06 Deep Agents

> Journal de progression de la refonte de l'atelier 06-deep-agents.
> Tâche isolée sur branche dédiée `atelier-06-deep-agents-refonte`.

---

## Session 2026-08-11 — Analyse et refonte

### 1. Erreur d'analyse corrigée

Lors de la première analyse, j'ai utilisé `glob(".agent/**/*")` qui a retourné
"No files found". J'en ai déduit que `.agent/` était vide et que les fichiers
SKILL.md et AGENTS.md n'existaient pas. C'était FAUX.

La commande `read` sur `.agent/memory/recruiter/` et `.agent/skills/recruiter/`
a révélé que les 6 fichiers existent bel et bien :
- `.agent/memory/recruiter/AGENTS.md` (20 lignes)
- `.agent/skills/recruiter/phase-first-contact/SKILL.md` (28 lignes)
- `.agent/skills/recruiter/phase-qualification/SKILL.md` (29 lignes)
- `.agent/skills/recruiter/phase-reformulation/SKILL.md` (29 lignes)
- `.agent/skills/recruiter/phase-closing/SKILL.md` (35 lignes)
- `.agent/skills/recruiter/phase-test-technique/SKILL.md` (30 lignes)

Tous les critères de `test_skills.py` sont satisfaits. Les tests unitaires
passent. Ma Phase 1 initiale (créer les fichiers `.agent/`) était donc inutile.

**Leçon retenue** : Toujours vérifier avec `read` sur le répertoire parent
avant de conclure qu'un répertoire est vide. Le glob peut échouer silencieusement
sur certains patterns.

### 2. Vrais problèmes identifiés

1. **Numérotation erronée** : 7 fichiers dans `atelier-06-deep-agents/` disent
   "Atelier 05" au lieu de "Atelier 06". La commande de lancement pointe vers
   `atelier-05-deep-agents` (répertoire inexistant).

2. **Décalage mission vs exercice** : Le GUIDE-ELEVE promet de créer un Deep
   Agent et simuler une conversation. L'exercice ne fait que tester des
   fonctions middleware en isolation. Aucun appel à `create_deep_agent()` ou
   `run_deep_turn()`.

3. **Pas de mini-lab dans l'exercice** : Le GUIDE-ELEVE décrit un mini-lab
   (varier qual_count et observer les skills) mais il n'était pas implémenté
   dans exercice.py.

4. **Concepts deepagents sous-exploités** : L'exercice ne touchait que
   `RecruitmentContext` et `read_skill_for_context`. Jamais
   `create_deep_agent()`, `run_deep_turn()`, ou `HarnessProfile`.

### 3. Refonte réalisée

#### Phase 1 — Numérotation (17 occurrences corrigées)

- 6 occurrences de "Atelier 05" → "Atelier 06" dans 6 fichiers
- 11 occurrences de "atelier-05-deep-agents" → "atelier-06-deep-agents" dans 2 fichiers
- "Pont avec AT06" → "Pont avec AT07" dans GUIDE-ELEVE.md
- Hors-périmètre (AT06) → (AT07/AT08) dans .claude/CLAUDE.md

#### Phase 2 — Réécriture de exercice.py

Le nouvel exercice a 5 TODOs qui suivent la progression pédagogique :

- **TODO 1** — Créer le Deep Agent (`get_deep_agent()`). L'élève voit l'agent
  compilé et sa méthode `.invoke()`.
- **TODO 2** — Simuler 3 conversations avec `run_deep_turn()` sur 3 contextes
  différents (premier contact, qualification, closing). L'élève observe que la
  réponse change radicalement selon le contexte.
- **TODO 3 (MINI-LAB)** — Explorer le chargement dynamique des skills. Une
  boucle sur 4 contextes (qual_count=0, 3, 6, is_closing=True) avec un tableau
  à remplir. Question de réflexion : "Pourquoi le skill change-t-il
  automatiquement ?"
- **TODO 4** — Explorer `build_context_prompt` avec 5 combinaisons (mémoire,
  next_field, objection, lien, refusal). L'élève observe les sections
  produites et la priorité de l'opt-out.
- **TODO 5 (Bonus)** — Explorer `HarnessProfile` avec questions de réflexion
  sur les tools/middleware exclus.

Le pattern "uncomment" est conservé (imports commentés + code commenté +
`raise NotImplementedError`), conforme à AT01, AT02, AT04, AT05.

#### Phase 3 — solution.py

Version décommentée du nouvel exercice.py, alignée 1:1 avec les TODOs.

#### Phase 4 — GUIDE-ELEVE.md

- Section "Étape 2" réécrite pour refléter les nouveaux TODOs 1 et 2
- Mini-lab lié explicitement au TODO 3 de l'exercice
- Tableau "Mesure-toi" mis à jour pour les 5 TODOs
- "Pont avec AT06" corrigé en "Pont avec AT07"

### 4. Vérification

- **test_middleware.py** : 31/32 passent. 1 échec préexistant (test_3b accent
  "expérience" vs "experience" dans le test).
- **test_skills.py** : 16/16 passent.
- **bugs/test_v1.py** : 2/2 passent.
- **bugs/test_v2.py** : échec préexistant (`create_harness_profile` n'existe
  plus en deepagents v0.7.5, l'API a changé).
- **bugs/test_v3.py** : 2/2 passent.

Les 2 échecs sont préexistants et non liés à la refonte :
1. test_3b : le test cherche "experience" (sans accent) mais le prompt
   contient "expérience" (avec accent).
2. test_v2 : `create_harness_profile` a été renommé dans deepagents v0.7.5.

### 5. Décisions architecturales

- **Conservation du pattern "uncomment"** : AT06 suit le même pattern que
  AT01, AT02, AT04, AT05. On conserve pour la cohérence.

- **Ajout de run_deep_turn()** : Le nouveau TODO 2 appelle `run_deep_turn()`
  avec 3 contextes. Nécessite une clé API, cohérent avec AT03.

- **Mini-lab intégré à l'exercice** : Le TODO 3 est un mini-lab codé
  directement dans exercice.py, pas juste décrit dans le GUIDE.

- **Conservation des bugs et checkpoints** : Les 3 bugs et checkpoints QCM
  sont bien conçus et n'ont pas besoin de modifications.

- **Isolation** : Branche `atelier-06-deep-agents-refonte` créée depuis main.
  Utilisation d'un worktree git isolé (`/tmp/atelier-06-refonte`) pour éviter
  les conflits avec le dev parallèle sur `feat/ateliers-08-09`.

### 6. Corrections de compatibilité deepagents v0.7.5

En testant l'exercice en tant qu'élève, j'ai découvert que le code de
`hirekit/deep_agent/` sur `main` n'était pas compatible avec `deepagents`
v0.7.5. Trois fichiers ont dû être corrigés :

#### middleware.py

- **Avant** : `create_recruitment_context_middleware()` retournait un dict
  `{"name": ..., "context_schema": ..., "before_model": ...}`.
- **Après** : Retourne une instance de `RecruitmentContextMiddleware`
  (hérite de `AgentMiddleware` de `langchain.agents.middleware`).
- **Raison** : `deepagents` v0.7.5 attend des objets `AgentMiddleware` avec
  un attribut `.name`, pas des dicts.

- **Avant** : Utilisait `before_model()` pour injecter un `SystemMessage`
  au début des messages.
- **Après** : Utilise `wrap_model_call()` pour fusionner le skill + contexte
  dans le `system_message` existant (ajouté par `deepagents`).
- **Raison** : Anthropic n'accepte pas plusieurs system messages non
  consécutifs. `deepagents` ajoute son propre system message après
  `before_model`, ce qui créait deux system messages non consécutifs.
  `wrap_model_call` est appelé après que tous les system messages soient
  construits, ce qui permet de fusionner safely.

#### harness_profile.py

- **Avant** : `create_harness_profile()` avec `excluded_tools=[...]` (list)
  et `excluded_middleware=["SummarizationMiddleware", "todoListMiddleware"]`.
- **Après** : `HarnessProfile()` avec `excluded_tools=frozenset([...])` et
  `excluded_middleware=frozenset(["SummarizationMiddleware"])`.
- **Raison** : `create_harness_profile` n'existe plus en v0.7.5. L'API
  attend `frozenset` au lieu de `list`. `TodoListMiddleware` n'est pas
  dans le stack par défaut (opt-in), donc on ne peut pas l'exclure.

- **Avant** : `register_harness_profile("claude-sonnet-4-5", profile)`.
- **Après** : `register_harness_profile("anthropic:claude-sonnet-4-5", profile)`.
- **Raison** : L'identifiant doit inclure le provider (`anthropic:`).

#### recruiter_agent.py

- **Avant** : `agent.withConfig(recursion_limit=200)`.
- **Après** : `agent.with_config(recursion_limit=200)` puis
  `config={"recursion_limit": 200}` dans `invoke()`.
- **Raison** : `withConfig` → `with_config` (API LangGraph a changé).

- **Avant** : `agent.invoke({"messages": formatted_messages}, {"context": context})`.
- **Après** : `agent.invoke({"messages": messages}, config={"recursion_limit": 200}, context=context)`.
- **Raison** : Le contexte doit être passé via le paramètre `context` de
  `invoke()`, pas via le config dict. Les messages doivent être passés
  comme objets `BaseMessage`, pas comme dicts.

### 7. Validation en tant qu'élève

J'ai testé l'exercice de A à Z en décommentant chaque TODO et en lançant
l'exercice avec une clé API Anthropic valide :

- **TODO 1** : L'agent est créé (`CompiledStateGraph`), `.invoke()` disponible.
- **TODO 2** : 3 conversations simulées. L'agent répond différemment selon
  le contexte (premier contact demande le nom, qualification demande le
  revenu, closing présente le test technique avec "2 semaines" et "150€").
- **TODO 3** : Le mini-lab affiche correctement les 4 skills chargés
  dynamiquement selon `qual_count` et `is_closing`.
- **TODO 4** : Les 5 combinaisons de `build_context_prompt` produisent
  les bonnes sections (infos candidat, prochaine question, objection, lien,
  opt-out). L'opt-out prend bien priorité absolue.