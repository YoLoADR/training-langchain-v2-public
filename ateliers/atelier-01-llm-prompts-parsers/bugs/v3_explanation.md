# Bug v3 — Pas de system prompt (human au lieu de system)

## Symptôme
Le modèle répond hors sujet. Il ne se comporte pas comme un recruteur mais comme un assistant générique.

## Cause
Dans `get_matching_prompt()`, le message `("system", MATCHING_SYSTEM)` a été remplacé par `("human", MATCHING_SYSTEM)`. Le LLM ne reçoit plus d'instructions de rôle.

## Effet
- Le modèle ne sait pas qu'il est un recruteur
- Les réponses sont génériques au lieu d'être orientées recrutement
- Le format JSON peut ne pas être respecté (le system prompt contient les instructions de format)

## Réparation
Remettre `("system", MATCHING_SYSTEM)` comme premier message du ChatPromptTemplate.