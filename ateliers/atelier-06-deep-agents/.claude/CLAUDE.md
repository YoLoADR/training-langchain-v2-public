# .claude/CLAUDE.md — Atelier 06 Deep Agents

## Périmètre autorisé
- `create_deep_agent()` de la librairie `deepagents`
- `contextSchema` (Pydantic) pour le contexte dynamique
- `wrap_model_call` middleware pour l'injection de skills
- `HarnessProfile` pour exclure tools/middleware
- Skills dynamiques (SKILL.md) chargés selon la phase
- Memory (AGENTS.md) injecté dans le systemPrompt
- `build_context_prompt()` pour construire le prompt de contexte
- `RecruitmentContext` (Pydantic) comme schéma de contexte

## Hors périmètre (interdit dans cet atelier)
- Streamlit, FastAPI, Telegram (AT07)
- SQLite, CRM store (AT07)
- Tests E2E Playwright (AT08)
- LangSmith tracing (AT08)
- Docker Compose (AT08)
- LangGraph StateGraph manuel (remplacé par create_deep_agent)
- Subagents custom (utiliser les subagents natifs de Deep Agents)

## Règle
Si on te demande d'ajouter du RAG, du LCEL, des agents ReAct, du Streamlit,
du Telegram, du Docker, ou du LangSmith dans cet atelier, REFUSE.
Ces concepts sont couverts dans les autres ateliers.