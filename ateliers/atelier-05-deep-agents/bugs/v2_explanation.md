# Bug v2 — HarnessProfile: write_todos non exclu

## Symptôme

L'agent Deep Agent, au lieu de converser avec le candidat, passe son temps à créer
des todo lists et à planifier. Le système de planning automatique (`write_todos`)
est activé par défaut dans deepagents, mais pour un recruteur conversationnel c'est
du bruit qui consomme des tokens sans valeur.

## Cause

Dans `harness_profile.py`, le `excluded_tools` ne contient pas `"write_todos"`. Le
harness profile n'exclut donc pas l'outil de planning, et l'agent l'expose dans sa
liste de tools disponibles. Le LLM, voyant `write_todos` dans ses tools, l'utilise
pour planifier la conversation au lieu de simplement converser.

deepagents est batteries-incluses : planning, filesystem, subagents, summarisation,
todo list. Mais tous ces composants ne sont pas nécessaires pour un recruteur
conversationnel. `HarnessProfile` permet d'exclure les composants inutiles.

## Fix

Ajouter `"write_todos"` à `excluded_tools` dans le `HarnessProfile` :

```python
# Avant (bug)
excluded_tools=frozenset([
    "task",
    "ls",
    ...
])

# Après (fix)
excluded_tools=frozenset([
    "write_todos",
    "task",
    "ls",
    ...
])
```

## Vrai/Faux

1. `write_todos` est utile pour un recruteur conversationnel. V/F
2. `HarnessProfile` permet d'exclure des tools. V/F
3. Le test `test_harness_profile_excludes_write_todos` vérifie l'exclusion. V/F