# Bug v1 — Temperature trop haute (0.9 au lieu de 0.1)

## Symptôme
Les réponses du LLM changent entre deux runs pour la même question. Le modèle est créatif au lieu d'être déterministe.

## Cause
`get_llm()` et `get_chat_model()` ont `temperature=0.9` comme défaut au lieu de `temperature=0.1`.

## Effet
- Non-déterminisme : la même question donne des réponses différentes
- Hallucinations amplifiées : le modèle puise dans des tokens improbables
- Extraction JSON instable : le parser peut échouer car le format varie

## Réparation
Remettre `temperature=0.1` (déterministe, fiable pour un recruteur IA).