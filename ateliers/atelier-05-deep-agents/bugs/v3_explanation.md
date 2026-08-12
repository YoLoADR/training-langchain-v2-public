# Bug v3 — SubAgent screener sans description (l'agent ne délègue jamais)

## Symptôme

Le subagent `screener` est défini et passé à `create_deep_agent()`, mais le main agent
ne l'invoque jamais via l'outil `task()`. Quand un candidat envoie son CV, le main
agent le traite lui-même au lieu de déléguer le screening au subagent spécialisé.

## Cause

La `description` du subagent est vide (`""`). Le main agent utilise la description pour
décider quand déléguer : si la description est vide, il ne sait pas que le subagent
existe ou à quoi il sert, donc il ne l'appelle jamais.

La `description` d'un `SubAgent` est ce que le main agent voit pour décider de la
délégation. C'est l'équivalent de la docstring d'un `@tool` : une description floue ou
vide = mauvaise sélection.

## Fix

Remplir la description du subagent avec une instruction claire et action-orientée :

```python
# Avant (bug)
SCREENER_SUBAGENT = {
    "name": "screener",
    "description": "",
    "system_prompt": "...",
}

# Après (fix)
SCREENER_SUBAGENT = {
    "name": "screener",
    "description": "Résume un CV en 200 mots maximum pour le screening initial.",
    "system_prompt": "...",
}
```

## Vrai/Faux

1. La description du subagent est ce que le main agent lit pour décider de déléguer. V/F
2. Un subagent sans description est quand même appelé si son nom est explicite. V/F
3. Le test `test_screener_subagent_has_description` détecte le bug. V/F