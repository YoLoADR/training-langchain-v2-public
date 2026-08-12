# TODOs — Intégration Ateliers 08 & 09 (Sécurité LLM)

> Légende : `[ ]` à faire · `[~]` en cours · `[x]` fait + preuve · `❌` bloqué

## Phase 1 — Isolation et copie

- [x] 1.1 Créer branche `feat/ateliers-08-09` depuis main
- [x] 1.2 Copier atelier-04-llm-kill-chain-lab → ateliers/atelier-08-llm-kill-chain
- [x] 1.3 Copier atelier-06-agentic-rag-lab → ateliers/atelier-09-agentic-rag
- [x] 1.4 Commit "Add ateliers 08-09 sources (raw copy)"

## Phase 2 — Corrections bugs AT08 (kill-chain)

- [x] 2.1 Ajouter `.gitignore` (racine AT08)
- [x] 2.2 Supprimer `__pycache__/` + `.DS_Store` dans AT08
- [x] 2.3 Ajouter `--status` à `inject-doc.py`
- [x] 2.4 Corriger log format dans `FORMATEUR-3-solution.md`
- [x] 2.5 Aligner code guardrails dans `FORMATEUR-3-solution.md` + `GUIDE-ELEVE.md`
- [x] 2.6 Corriger `app.log` → `/tmp/chatbot-prompts.log`
- [x] 2.7 Créer `deploy/phishing-demo/emails-demo.txt` fallback
- [x] 2.8 Documenter `get_chain(mode)` dans `rag.py`
- [x] 2.9 Commit "Fix AT08 bugs"

## Phase 3 — Corrections bugs AT09 (agentic-rag)

- [x] 3.1 Ajouter `.gitignore` (racine AT09)
- [x] 3.2 Supprimer `__pycache__/` dans AT09
- [x] 3.3 Fix `require()` cache dans `bugs/check.js`
- [x] 3.4 Ajouter `set -e` dans `deploy/check-all.sh`
- [x] 3.5 Ajouter `set -e` dans `deploy/cleanup-atelier06.sh`
- [x] 3.6 Supprimer `send_summary_email` dans `guardrails.py`
- [x] 3.7 Retirer `version: "3.9"` dans docker-compose.yml (×2 ateliers)
- [x] 3.8 Commit "Fix AT09 bugs"

## Phase 4 — Module hirekit/security/

- [x] 4.1 Créer `hirekit/security/__init__.py`
- [x] 4.2 `hirekit/security/guardrails.py` (AT08)
- [x] 4.3 `hirekit/security/audit.py` (AT08)
- [x] 4.4 `hirekit/security/agent_guard.py` (AT09)
- [x] 4.5 `hirekit/security/tool_audit.py` (AT09)
- [x] 4.6 Commit "Add hirekit/security/ module"

## Phase 5 — AT08 format standard

- [x] 5.1 `exercice.py` (skeleton TODOs)
- [x] 5.2 `solution.py` (référence)
- [x] 5.3 `GUIDE-ELEVE.md` (format standard)
- [x] 5.4 `bugs/` (3 × test_vN.py + vN.patch + vN_explanation.md)
- [x] 5.5 `checkpoints/` (check_1.py + check_final.py)
- [x] 5.6 `.cursorrules`
- [x] 5.7 Commit "AT08 standard format"

## Phase 6 — AT09 format standard

- [x] 6.1 `exercice.py` (skeleton TODOs)
- [x] 6.2 `solution.py` (référence)
- [x] 6.3 `GUIDE-ELEVE.md` (format standard)
- [x] 6.4 `bugs/` (3 × test_vN.py + vN.patch + vN_explanation.md)
- [x] 6.5 `checkpoints/` (check_1.py + check_final.py)
- [x] 6.6 `.cursorrules`
- [x] 6.7 Commit "AT09 standard format"

## Phase 7 — Tests et validation

- [x] 7.1 `pytest tests/test_security/ -v` passe (63 tests)
- [x] 7.2 `ruff check hirekit/security/ tests/test_security/` passe (0 erreurs)
- [x] 7.3 Commit tests

## Phase 8 — Branches et doc

- [x] 8.1 Créer branche `atelier/08-llm-kill-chain`
- [x] 8.2 Créer branche `atelier/09-agentic-rag`
- [x] 8.3 Mettre à jour README.md
- [x] 8.4 Mettre à jour PROGRAMME-LANGCHAIN.md
- [ ] 8.5 Commit final + push