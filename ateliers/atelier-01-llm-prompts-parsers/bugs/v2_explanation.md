# Bug v2 — max_tokens=50 (réponse tronquée)

## Symptôme
La réponse du LLM s'arrête en plein milieu d'une phrase. L'extraction JSON échoue car le JSON est incomplet.

## Cause
`get_llm()` et `get_chat_model()` ont `max_tokens=50` comme défaut au lieu de `max_tokens=1024`.

## Effet
- Réponses tronquées au milieu d'une phrase
- JSON invalide (incomplet) → le PydanticOutputParser lève une erreur
- Données d'extraction perdues

## Réparation
Remettre `max_tokens=1024` (assez pour un CV complet ou un MatchResult).