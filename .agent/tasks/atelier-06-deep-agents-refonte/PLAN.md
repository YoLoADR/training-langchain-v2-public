# Plan — Refonte Atelier 06 Deep Agents

> Refonte de l'atelier 06-deep-agents pour aligner l'exercice sur la mission du GUIDE-ELEVE
> et les concepts de la documentation deepagents.
> Créé le 2026-08-11. Tâche isolée sur branche dédiée.

## 1. Contexte

### 1.1 Problème signalé par l'utilisateur

L'utilisateur a identifié que l'atelier `atelier-06-deep-agents` :
- Ne respecte pas les patterns des autres formations (exercices trop légers)
- L'élève ne fait que décommenter — pas de curiosité développée, pas de scénarios multiples
- Ne se base pas entièrement sur les concepts de la doc deepagents
- Donne des erreurs, n'est pas finalisé, a des trous et des incohérences

### 1.2 Analyse approfondie — erreurs identifiées

#### Erreur d'analyse corrigée : `.agent/` n'est PAS vide

Lors de la première analyse, le glob `.agent/**/*` a retourné "No files found",
laissant croire que les fichiers SKILL.md et AGENTS.md n'existaient pas. C'était
FAUX : les 6 fichiers existent bel et bien et sont bien écrits. Les tests
`test_skills.py` et `test_middleware.py` passent.

#### Vrais problèmes identifiés

1. **Numérotation erronée** : 7 fichiers dans `atelier-06-deep-agents/` disent
   "Atelier 05" au lieu de "Atelier 06". La commande de lancement pointe vers
   `atelier-05-deep-agents` (répertoire inexistant). C'est un artefact de copie
   quand l'atelier Deep Agents était originellement numéroté 05.

2. **Décalage mission vs exercice** : Le GUIDE-ELEVE promet "Crée un Deep Agent
   avec create_deep_agent() et 4 couches, simule une conversation de recrutement,
   charge dynamiquement le bon SKILL.md, persiste le contexte candidat, détecte
   les objections". Mais l'exercice ne fait que tester `RecruitmentContext`,
   `read_skill_for_context()` et `build_context_prompt()` comme des fonctions
   pures. **Aucun appel à `create_deep_agent()` ou `run_deep_turn()` n'est
   exécuté. Aucune conversation n'est simulée.**

3. **Pas de mini-lab dans l'exercice** : Le GUIDE-ELEVE décrit un mini-lab
   (lignes 197-216) où l'élève fait varier `qual_count` (0, 3, 6) et observe
   quel SKILL.md est chargé, avec un tableau à remplir. Ce mini-lab n'est PAS
   implémenté dans `exercice.py`. Le TODO 3 de l'exercice teste un seul cas
   (`qual_count=0`) avec un assert, ce n'est pas un mini-lab comparatif.

4. **Concepts deepagents sous-exploités** : La doc officielle couvre 12+
   concepts (`create_deep_agent`, `contextSchema`, `beforeModel`,
   `HarnessProfile`, `SubAgentMiddleware`, `SummarizationMiddleware`,
   `SkillsMiddleware`, `MemoryMiddleware`, `FilesystemMiddleware`,
   `TodoListMiddleware`, `interrupt_on`, `permissions`). L'exercice n'en touche
   que 2 (`contextSchema` via `RecruitmentContext`, `beforeModel` via
   `read_skill_for_context`). `create_deep_agent()` est importé mais jamais
   appelé. `HarnessProfile` est mentionné dans le GUIDE mais pas testé.

5. **Pattern de l'exercice** : L'exercice suit le même pattern que AT01, AT02,
   AT04, AT05 (imports commentés + code commenté + `raise NotImplementedError`).
   C'est conforme. La différence est que les autres ateliers, une fois
   décommentés, font quelque chose de significatif (appellent un LLM, créent
   un agent, exécutent une chaîne RAG). AT06 décommenté ne fait que tester des
   fonctions middleware en isolation.

### 1.3 Ce qui est bon (à conserver)

- Les 6 fichiers `.agent/` (AGENTS.md + 5 SKILL.md) sont bien écrits
- Le GUIDE-ELEVE a un bon glossaire de concepts
- Les 3 bugs (v1 skills inversés, v2 AGENTS.md manquant, v3 opt-out) sont bien conçus
- Les checkpoints QCM sont pertinents
- Le code `hirekit/deep_agent/` est correct et bien architecturé
- Les tests unitaires passent

## 2. Plan d'exécution

### Phase 1 — Corriger la numérotation (7 fichiers)

Remplacer `Atelier 05` → `Atelier 06` et `atelier-05-deep-agents` →
`atelier-06-deep-agents` dans :
- `exercice.py` (lignes 3, 17)
- `solution.py` (ligne 3)
- `check_1.py` (ligne 1)
- `check_final.py` (ligne 1)
- `.claude/CLAUDE.md` (ligne 1)
- `GUIDE-ELEVE.md` (lignes 1, 34, 193, 224, 238-251, 266)

### Phase 2 — Réécrire `exercice.py`

**Objectif** : que l'élève crée un vrai Deep Agent, simule des conversations,
et explore les concepts via un mini-lab — pas juste tester des fonctions.

**Nouveaux TODOs** :

```
TODO 1 — Créer le Deep Agent
  → from hirekit.deep_agent.recruiter_agent import get_deep_agent
  → agent = get_deep_agent()
  → Vérifier que l'agent est créé (objet avec .invoke())

TODO 2 — Simuler une conversation de recrutement (3 contextes)
  → from hirekit.deep_agent.recruiter_agent import run_deep_turn
  → from hirekit.deep_agent.middleware import RecruitmentContext
  → 3 appels à run_deep_turn() avec contextes différents:
     a) Premier contact: qual_count=0, stage="new", message="Bonjour"
     b) Qualification: qual_count=3, memory_prompt, next_field="location"
     c) Closing: qual_count=6, is_closing=True, show_test_and_link=True
  → Observer comment la réponse change selon le contexte

TODO 3 — MINI-LAB: Explorer le chargement dynamique des skills
  → from hirekit.deep_agent.middleware import read_skill_for_context
  → Boucle sur 4 contextes (qual_count=0, 3, 6, is_closing=True)
  → Remplir un tableau: qual_count → skill chargé
  → Question: "Pourquoi le skill change-t-il automatiquement ?"

TODO 4 — Explorer build_context_prompt (5 combinaisons)
  → from hirekit.deep_agent.middleware import build_context_prompt
  → 5 contextes: mémoire seule, next_field, objection, lien, refusal
  → Observer quelles sections sont produites

TODO 5 (Bonus) — Explorer HarnessProfile
  → Lire hirekit/deep_agent/harness_profile.py
  → Questions: quels tools sont exclus ? Pourquoi ?
```

**Pattern conservé** : imports commentés + code commenté + `raise NotImplementedError`.
Conforme à AT01, AT02, AT04, AT05.

### Phase 3 — Mettre à jour `solution.py`

Version décommentée du nouvel exercice.py.

### Phase 4 — Mettre à jour `GUIDE-ELEVE.md`

- Numérotation déjà corrigée en Phase 1
- Remplacer "Étape 2 — Construire l'agent et simuler une conversation"
  pour refléter les nouveaux TODOs 2-4
- Lier le mini-lab (lignes 197-216) au TODO 3 de l'exercice
- Mettre à jour le tableau "Mesure-toi" pour les nouveaux TODOs
- Conserver : glossaire, bug hunt, bonus, wrap-up

### Phase 5 — Vérification

```bash
pytest tests/unit/test_middleware.py -v
pytest tests/unit/test_skills.py -v
pytest ateliers/atelier-06-deep-agents/bugs/test_v1.py -v
pytest ateliers/atelier-06-deep-agents/bugs/test_v2.py -v
pytest ateliers/atelier-06-deep-agents/bugs/test_v3.py -v
```

### Phase 6 — Git + documentation

- Commit sur branche dédiée
- Mettre à jour todos.md et insights.md

## 3. Points de vigilance

1. **`run_deep_turn()` nécessite une clé API** — cohérent avec AT03 qui appelle
   aussi le LLM via `rag_chain.invoke()`. Le GUIDE-ELEVE liste déjà `.env` avec
   clé API dans les prérequis.

2. **Les tests unitaires passent déjà** puisque les fichiers `.agent/` existent.

3. **Les bug tests (v1, v2, v3) passent** pour la même raison.

4. **Le `.claude/CLAUDE.md`** mentionne "Subagents custom" comme hors-périmètre —
   on garde les subagents dans le Bonus du GUIDE-ELEVE, pas dans l'exercice.

5. **Travailler de manière isolée** — un dev tente une tâche similaire en
   parallèle. Utiliser une branche git dédiée et ne pas toucher aux fichiers
   hors `atelier-06-deep-agents/`.