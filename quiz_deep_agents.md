# Quiz d'introduction — Deep Agents avec LangChain

**13 questions QCM • Format Mentimeter**
*Contraintes : 150 car. max / énoncé — 60 car. max / option*

---

## SLIDE 1A — QUESTION 1/13

**Énoncé :** Quelle limite d'un agent ReAct simple justifie de passer à un Deep Agent ?

- **A.** Il ne peut pas planifier une tâche multi-étapes
- **B.** Il ne supporte que des requêtes en anglais
- **C.** Il consomme trop de tokens par appel
- **D.** Il ne peut pas appeler plus d'un outil par tour

## SLIDE 1B — RÉPONSE 1/13

**Réponse : A. Il ne peut pas planifier une tâche multi-étapes**

💡 **Pourquoi cette réponse ?**
Un agent ReAct reste réactif : il décide tour par tour, sans mémoire de plan global. Un Deep Agent apporte un plan persistant (todo list), un filesystem, des subagents et un context management — tout le "harness" que ReAct n'a pas.

⚠️ **Points d'attention**
Un ReAct suffit pour des questions courtes et outillées. Le Deep Agent a un coût : prompt plus long, middlewares à configurer, latence supérieure. À réserver aux tâches vraiment longues ou multi-étapes.

🎯 **Concept clé**
Le Deep Agent étend l'agent : on garde la boucle LLM + outils, mais on y ajoute un "harness" (cadre) qui gère planning, mémoire, skills et délégation.

📖 **Lexique**
- **ReAct** : Pattern d'agent où le LLM alterne raisonnement et action, tour par tour.
- **Harness** : Cadre d'exécution batteries-inclu qui enveloppe le LLM avec capacités built-in.

---

## SLIDE 2A — QUESTION 2/13

**Énoncé :** Qu'est-ce que `create_deep_agent()` par rapport à un simple appel LLM ?

- **A.** Un nouveau modèle LLM ré-entraîné pour les tâches longues
- **B.** Un LLM local plus performant que les API cloud
- **C.** Un harness qui assemble LLM + outils + plan + mémoire
- **D.** Une interface graphique pour configurer un agent

## SLIDE 2B — RÉPONSE 2/13

**Réponse : C. Un harness qui assemble LLM + outils + plan + mémoire**

💡 **Pourquoi cette réponse ?**
`create_deep_agent()` est une usine qui assemble un agent complet : modèle, system prompt, outils natifs (write_file, read_file, task, write_todos), middlewares (Skills, Memory, Summarization), subagents et context schema. Au lieu de monter chaque pièce soi-même, on donne une spec et l'usine assemble.

⚠️ **Points d'attention**
Le LLM ne change pas : c'est le même modèle (Claude, GPT, etc.). Ce qui change, c'est l'environnement d'exécution autour — middlewares, outils, plan, filesystem. Le "comportement deep" vient du harness, pas du modèle.

🎯 **Concept clé**
Comprendre cette distinction évite la confusion : un Deep Agent = LLM + harness (plan, filesystem, subagents, skills, memory). Le modèle reste identique, c'est son cadre qui s'enrichit.

📖 **Lexique**
- **Usine (factory)** : Fonction qui construit un objet complet à partir d'une spec.
- **Batteries-inclu** : Se dit d'un composant qui fournit tout le nécessaire sans ajout manuel.

---

## SLIDE 3A — QUESTION 3/13

**Énoncé :** Quelles sont les 4 couches de l'architecture Deep Agents ?

- **A.** Input → Processing → Output → Feedback
- **B.** Prompt → LLM → Tools → Response
- **C.** systemPrompt, memory, skills, contextSchema
- **D.** Query → Retrieval → Generation → Citation

## SLIDE 3B — RÉPONSE 3/13

**Réponse : C. systemPrompt, memory, skills, contextSchema**

💡 **Pourquoi cette réponse ?**
L'architecture Deep Agents repose sur 4 couches : (1) systemPrompt = identité statique + règles globales, (2) memory = AGENTS.md injecté au démarrage, (3) skills = SKILL.md chargés dynamiquement par middleware, (4) contextSchema = contexte Pydantic injecté avant chaque appel LLM.

⚠️ **Points d'attention**
Les couches 2 et 3 sont souvent confondues : AGENTS.md (memory) contient les règles globales, SKILL.md (skills) contient les comportements par phase. AGENTS.md est lu une fois, SKILL.md est rechargé selon le contexte.

🎯 **Concept clé**
Maîtriser ces 4 couches permet de lire n'importe quel Deep Agent et de comprendre où injecter un comportement : identité, règles globales, compétence contextuelle, ou état dynamique.

📖 **Lexique**
- **systemPrompt** : Instructions de cadrage données au LLM avant chaque question.
- **contextSchema** : Schéma Pydantic décrivant le contexte dynamique injecté avant chaque appel.

---

## SLIDE 4A — QUESTION 4/13

**Énoncé :** Que fait le middleware `beforeModel` dans un Deep Agent ?

- **A.** Il remplace le modèle LLM par un modèle plus petit
- **B.** Il s'exécute AVANT chaque appel LLM pour injecter du contexte
- **C.** Il filtre les outils disponibles après l'appel LLM
- **D.** Il compile le graphe LangGraph au démarrage

## SLIDE 4B — RÉPONSE 4/13

**Réponse : B. Il s'exécute AVANT chaque appel LLM pour injecter du contexte**

💡 **Pourquoi cette réponse ?**
`beforeModel` est un hook exécuté avant chaque appel au modèle. Il peut modifier l'état (messages) en injectant un SystemMessage avec du contenu dynamique : le bon SKILL.md selon la phase, les infos candidat, la prochaine question, l'objection détectée. Le LLM reçoit un prompt enrichi sans le savoir.

⚠️ **Points d'attention**
Le LLM ne "sait" pas qu'un middleware a modifié son prompt : il reçoit juste une liste de messages plus riche. C'est transparent pour lui. C'est ce qui rend le middleware puissant mais aussi dangereux : un mauvais middleware peut polluer le prompt silencieusement.

🎯 **Concept clé**
Le middleware `beforeModel` est le "secrétaire" de l'agent : il prépare le dossier avant chaque entretien. Le recruteur (LLM) n'a plus qu'à conduire la conversation avec le bon manuel en main.

📖 **Lexique**
- **Hook** : Point d'extension où du code personnalisé s'exécute à un moment précis du cycle.
- **SystemMessage** : Message de système injecté dans la conversation pour cadrer le LLM.

---

## SLIDE 5A — QUESTION 5/13

**Énoncé :** À quoi sert le `contextSchema` (Pydantic) dans un Deep Agent ?

- **A.** À valider le type des outils appelés par l'agent
- **B.** À décrire le contexte dynamique injecté avant chaque appel LLM
- **C.** À schématiser la base de données vectorielle
- **D.** À typer les réponses finales de l'agent

## SLIDE 5B — RÉPONSE 5/13

**Réponse : B. À décrire le contexte dynamique injecté avant chaque appel LLM**

💡 **Pourquoi cette réponse ?**
Le `contextSchema` est un modèle Pydantic qui décrit les champs du contexte dynamique : `qual_count`, `stage`, `memory_prompt`, `next_field`, `objection_key`, etc. Le middleware `beforeModel` reçoit ce contexte et l'utilise pour personnaliser le prompt avant chaque appel LLM.

⚠️ **Points d'attention**
Le `contextSchema` ne valide PAS les outils ni les réponses : il décrit l'état conversationnel. C'est une "fiche de suivi" que le manager remplit avant chaque entretien, pas un contrat sur les outputs de l'agent.

🎯 **Concept clé**
Le `contextSchema` est ce qui rend un Deep Agent contextuel : au lieu d'un prompt statique, on a un prompt qui s'adapte à la phase, au candidat, à l'objection. C'est le pont entre l'état applicatif et le LLM.

📖 **Lexique**
- **Pydantic** : Bibliothèque Python de validation de données via des classes typées.
- **État conversationnel** : Données décrivant où en est la conversation (phase, candidat, champs remplis).

---

## SLIDE 6A — QUESTION 6/13

**Énoncé :** Comment le middleware choisit-il quel SKILL.md charger ?

- **A.** Il les charge tous au démarrage, puis les cache
- **B.** Il lit les champs du contexte (qual_count, is_closing)
- **C.** Il demande au LLM quel skill il veut
- **D.** Il sélectionne au hasard parmi les skills disponibles

## SLIDE 6B — RÉPONSE 6/13

**Réponse : B. Il lit les champs du contexte (qual_count, is_closing)**

💡 **Pourquoi cette réponse ?**
La fonction `read_skill_for_context()` inspecte le `RecruitmentContext` : `qual_count=0` → `phase-first-contact`, `qual_count 1-5` → `phase-qualification`, `qual_count=6` → `phase-reformulation`, `is_closing=True` → `phase-closing`. C'est du code déterministe, pas une décision du LLM.

⚠️ **Points d'attention**
C'est le développeur qui code la logique de sélection, pas le LLM. Si la logique est mauvaise (ex : oublier `is_closing`), le mauvais skill est chargé silencieusement. Le LLM ne peut pas corriger — il ne voit que le résultat.

🎯 **Concept clé**
La sélection des skills est déterministe et code-side. C'est une différence clé avec le `SkillsMiddleware` natif (progressive disclosure) où l'agent décide lui-même quel skill charger via `read_file`.

📖 **Lexique**
- **Déterministe** : Le même input produit toujours le même output, sans aléa.
- **Progressive disclosure** : Injecter d'abord les métadonnées, puis le contenu complet à la demande.

---

## SLIDE 7A — QUESTION 7/13

**Énoncé :** Quelle est la différence entre AGENTS.md et SKILL.md ?

- **A.** AGENTS.md est lu par l'utilisateur, SKILL.md par le LLM
- **B.** AGENTS.md = règles globales, SKILL.md = comportement par phase
- **C.** AGENTS.md est optionnel, SKILL.md est obligatoire
- **D.** Aucune, ce sont deux noms pour le même fichier

## SLIDE 7B — RÉPONSE 7/13

**Réponse : B. AGENTS.md = règles globales, SKILL.md = comportement par phase**

💡 **Pourquoi cette réponse ?**
AGENTS.md contient les règles globales qui s'appliquent à toutes les phases ("tu parles français, tu recadres le hors sujet, tu ne donnes jamais d'URL"). Il est lu une fois au démarrage et injecté dans le systemPrompt. SKILL.md contient le comportement attendu pour une phase donnée ("premier contact", "qualification", "closing") et est rechargé dynamiquement.

⚠️ **Points d'attention**
AGENTS.md est statique (une injection au démarrage), SKILL.md est dynamique (rechargé à chaque tour selon le contexte). Confondre les deux mène à mettre des règles de phase dans AGENTS.md, qui devient énorme et inefficace.

🎯 **Concept clé**
Cette séparation est le cœur de l'architecture Deep Agents : règles globales (AGENTS.md) vs compétences contextuelles (SKILL.md). Comme un employé qui connaît le règlement intérieur (AGENTS.md) et sort la fiche réflexe adaptée à la situation (SKILL.md).

📖 **Lexique**
- **Règles globales** : Instructions qui s'appliquent à toutes les phases, indépendamment du contexte.
- **Fiche réflexe** : Document court décrivant la conduite à tenir dans une situation précise.

---

## SLIDE 8A — QUESTION 8/13

**Énoncé :** À quoi sert le `HarnessProfile` dans l'atelier ?

- **A.** À choisir le modèle LLM selon la charge du GPU
- **B.** À exclure certains tools et middleware du harness Deep Agents
- **C.** À profiler les performances de l'agent en production
- **D.** À générer un profil de candidat automatiquement

## SLIDE 8B — RÉPONSE 8/13

**Réponse : B. À exclure certains tools et middleware du harness Deep Agents**

💡 **Pourquoi cette réponse ?**
Le `HarnessProfile` est une configuration qui permet d'exclure des tools et middleware du harness. Dans l'atelier, `register_recruiter_harness_profile()` exclut `write_todos`, `task`, `SummarizationMiddleware` et `todoListMiddleware` — car le recruteur fait de la conversation, pas de la planification.

⚠️ **Points d'attention**
Exclure un tool ne le rend pas "interdit" : il n'est simplement pas injecté dans le prompt. Le LLM ne le voit pas, donc ne l'appelle pas. Si on oublie d'exclure `write_todos`, l'agent fait des todo lists au lieu de converser (voir Bug v2).

🎯 **Concept clé**
Le `HarnessProfile` est l'équivalent des "réglages usine" : on dit à l'usine quels accessoires on ne veut pas. Un agent n'est pas plus capable avec tous les tools — il est plus capable avec les bons tools, ni plus ni moins.

📖 **Lexique**
- **Excluded tools** : Outils retirés du harness pour ne pas polluer le prompt du LLM.
- **Excluded middleware** : Middlewares désactivés (ex : SummarizationMiddleware pour conversations courtes).

---

## SLIDE 9A — QUESTION 9/13

**Énoncé :** Que fait `build_context_prompt()` dans le middleware ?

- **A.** Il construit le system prompt de l'agent au démarrage
- **B.** Il génère le prompt système complet de l'agent
- **C.** Il assemble les sections de contexte dynamique (infos, question, objection)
- **D.** Il compile le graphe LangGraph de l'agent

## SLIDE 9B — RÉPONSE 9/13

**Réponse : C. Il assemble les sections de contexte dynamique (infos, question, objection)**

💡 **Pourquoi cette réponse ?**
`build_context_prompt()` construit le prompt de contexte dynamique à partir du `RecruitmentContext`. Elle assemble les sections : infos candidat, prochaine question, lien, objection, opt-out. Chaque section n'apparaît que si le champ correspondant est non-null dans le contexte.

⚠️ **Points d'attention**
`build_context_prompt()` ne produit PAS le system prompt complet : il produit un complément injecté par `beforeModel` en plus du SKILL.md. Le system prompt final = identité + AGENTS.md + SKILL.md + build_context_prompt().

🎯 **Concept clé**
Cette fonction est le "briefing du manager" avant chaque appel : "Infos candidat : Nathan, débutant. Prochaine question : disponibilité. Objection : trop_cher → tactique : reformuler la valeur." Le recruteur n'a plus qu'à conduire.

📖 **Lexique**
- **Section** : Bloc de texte conditionnellement inclus dans le prompt selon le contexte.
- **Opt-out** : Demande du candidat de ne plus être contacté — priorité absolue sur tout le reste.

---

## SLIDE 10A — QUESTION 10/13

**Énoncé :** Quelle est la différence entre `SkillsMiddleware` natif et le middleware maison ?

- **A.** Le natif charge tout, le maison ne charge rien
- **B.** Le natif fait de la progressive disclosure, le maison injecte tout
- **C.** Le natif est plus rapide, le maison plus précis
- **D.** Aucune, ce sont deux implémentations équivalentes

## SLIDE 10B — RÉPONSE 10/13

**Réponse : B. Le natif fait de la progressive disclosure, le maison injecte tout**

💡 **Pourquoi cette réponse ?**
Le `SkillsMiddleware` natif injecte d'abord seulement les métadonnées (nom + description) des skills disponibles, puis l'agent charge le contenu complet à la demande via `read_file`. Le middleware maison injecte directement le contenu complet du SKILL.md dans le system prompt — tous les skills "ouverts sur le bureau".

⚠️ **Points d'attention**
Le natif consomme moins de tokens (on ne charge que ce qu'on utilise) mais demande un tour supplémentaire (l'agent doit appeler `read_file`). Le maison est plus direct mais alourdit le prompt. Trade-off latence vs économie de tokens.

🎯 **Concept clé**
C'est la différence entre un catalogue de manuels (natif : on voit la table des matières, on demande le manuel complet si besoin) et tous les manuels ouverts sur le bureau (maison : tout est là, mais encombrant).

📖 **Lexique**
- **Progressive disclosure** : Révéler l'information progressivement, d'abord le résumé puis le détail.
- **Métadonnées** : Données décrivant les données (ici : nom + description du skill, pas son contenu).

---

## SLIDE 11A — QUESTION 11/13

**Énoncé :** À quoi sert un `SubAgent` dans un Deep Agent ?

- **A.** À remplacer le main agent quand il tombe en panne
- **B.** À exécuter des sous-tâches spécialisées via l'outil `task()`
- **C.** À surveiller les performances du main agent
- **D.** À gérer la mémoire de l'agent principal

## SLIDE 11B — RÉPONSE 11/13

**Réponse : B. À exécuter des sous-tâches spécialisées via l'outil `task()`**

💡 **Pourquoi cette réponse ?**
Un subagent est un agent spécialisé que le main agent peut invoquer via l'outil `task()`. Le main agent orchestre, les subagents exécutent les sous-tâches. Dans l'atelier, `SCREENER_SUBAGENT` résume les CV en 200 mots : le main agent délègue le screening quand il en a besoin.

⚠️ **Points d'attention**
Le main agent ne délègue que s'il sait quand le faire — et il le sait grâce à la `description` du subagent. Si la description est vide (voir Bug v3), le main agent ne l'invoque jamais, même si le subagent existe. La description est le contrat de délégation.

🎯 **Concept clé**
Le subagent est l'équivalent d'un expert que le manager appelle en renfort : le manager ne fait pas le travail lui-même, il délègue et récupère le résultat. La délégation se décide via la description, pas via le code.

📖 **Lexique**
- **Orchestration** : Coordination de plusieurs composants par un agent principal.
- **Délégation** : Transfert d'une sous-tâche à un subagent spécialisé.

---

## SLIDE 12A — QUESTION 12/13

**Énoncé :** À quoi sert `interrupt_on` dans `create_deep_agent()` ?

- **A.** À interrompre l'agent après N tours pour économiser des tokens
- **B.** À mettre l'agent en pause avant un tool pour validation humaine
- **C.** À couper l'agent si l'utilisateur quitte la session
- **D.** À ignorer certains tools automatiquement

## SLIDE 12B — RÉPONSE 12/13

**Réponse : B. À mettre l'agent en pause avant un tool pour validation humaine**

💡 **Pourquoi cette réponse ?**
`interrupt_on={"write_file": True}` met l'agent en pause AVANT l'exécution de `write_file`, pour validation humaine. C'est le mécanisme de human-in-the-loop (HITL) : l'agent fait la demande, l'humain valide, puis l'agent continue. Utile pour les actions destructives (écriture, exécution, envoi).

⚠️ **Points d'attention**
`interrupt_on` nécessite un `checkpointer` (pour sauvegarder l'état pendant la pause). Dans l'atelier, `checkpointer=False` → `interrupt_on` n'est pas activé. Le recruteur est conversationnel, pas d'actions destructives. À activer si on ajoute l'envoi d'emails ou la modification d'un CRM.

🎯 **Concept clé**
L'HITL est ce qui rend un agent safe en production : avant chaque action irréversible, l'humain valide. C'est l'équivalent du valideur de chéquier — l'agent fait la demande, le banquier signe.

📖 **Lexique**
- **Human-in-the-loop (HITL)** : Mécanisme où un humain intervient dans le cycle de l'agent pour valider.
- **Checkpointer** : Composant qui sauvegarde l'état du graphe entre deux exécutions (pour reprise après pause).

---

## SLIDE 13A — QUESTION 13/13

**Énoncé :** Votre Deep Agent charge systématiquement le mauvais SKILL.md. Premier réflexe ?

- **A.** Augmenter la temperature du LLM pour plus de créativité
- **B.** Vérifier la logique de `read_skill_for_context()` dans le middleware
- **C.** Passer à un modèle LLM plus gros et plus coûteux
- **D.** Ajouter plus de SKILL.md pour donner plus de choix

## SLIDE 13B — RÉPONSE 13/13

**Réponse : B. Vérifier la logique de `read_skill_for_context()` dans le middleware**

💡 **Pourquoi cette réponse ?**
La sélection des skills est déterministe et code-side : c'est `read_skill_for_context()` qui décide, pas le LLM. Si le mauvais skill est chargé, c'est que la logique de sélection (les conditions sur `qual_count`, `is_closing`, `stage`) est mauvaise ou incomplète. Le LLM ne peut pas corriger — il ne voit que le résultat.

⚠️ **Points d'attention**
Changer de LLM ou la temperature avant d'auditer le middleware est l'erreur classique : on jette de la puissance de calcul sur un problème de code. Le LLM fait du mieux qu'il peut avec le SKILL.md qu'on lui donne — c'est nous qui donnons le mauvais.

🎯 **Concept clé**
Règle d'or des Deep Agents : avant d'incriminer le modèle, lire les middlewares. Le middleware est le "secrétaire" — si le secrétaire donne le mauvais dossier, le recruteur travaille avec le mauvais manuel. Toujours commencer par auditer `beforeModel`.

📖 **Lexique**
- **Logique de sélection** : Code déterministe qui choisit quel skill charger selon le contexte.
- **Audit de middleware** : Vérification du code qui s'exécute avant chaque appel LLM.