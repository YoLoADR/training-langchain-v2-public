# Plan — Intégration Ateliers 08 & 09 (Sécurité LLM)

> Adaptation de deux ateliers cybersecurity (pre-training-cybersecurity) au format
> training-langchain-v2. Les concepts sont bons mais les TPs sources sont bugués.
> Objectif : corriger tous les bugs, adapter au format existant, versionner en isolation.

## 1. Sources

| Atelier source | Cible | Concepts |
|---|---|---|
| `pre-training-cybersecurity/lab/atelier-04-llm-kill-chain-lab` | `ateliers/atelier-08-llm-kill-chain` | Prompt injection (direct + indirect via RAG), exfiltration, guardrails, forensic |
| `pre-training-cybersecurity/lab/atelier-06-agentic-rag-lab` | `ateliers/atelier-09-agentic-rag` | Agentic RAG, EchoLeak, excessive agency, egress filtering, HITL, spotlighting |

## 2. Format cible (pattern ateliers existants)

```
ateliers/atelier-0X-nom/
├── GUIDE-ELEVE.md               # Mission, pré-vol, périmètre, pistes, carnet de bord, tronc commun, sprint, bonus, wrap-up
├── exercice.py                  # Skeleton avec 4-5 TODOs commentés
├── solution.py                  # Référence formateur
├── .claude/CLAUDE.md            # Garde-fou scope
├── .cursorrules                 # Garde-fou scope
├── bugs/                        # 3 × (test_vN.py + vN.patch + vN_explanation.md)
├── checkpoints/                 # check_1.py + check_final.py (QCM Python)
└── apps/                        # Applis Docker conservées (corrigées)
```

## 3. Nouveaux modules hirekit

```
hirekit/security/
├── __init__.py
├── guardrails.py                # AT08 : check_input(), check_output(), InjectionDetector
├── audit.py                     # AT08 : parse_chatbot_logs(), detect_iocs()
├── agent_guard.py               # AT09 : EgressAllowlist, HumanInTheLoop, spotlight()
└── tool_audit.py                # AT09 : parse_tool_logs(), detect_echoleak_iocs()
```

## 4. Bugs à corriger (source → cible)

### Atelier 08 (ex-04 kill-chain)

| # | Fichier | Bug | Fix |
|---|---|---|---|
| 1 | `apps/soluvia-chatbot-lab/inject-doc.py` | `--status` référencé dans 3 docs mais inexistant | Ajouter flag `--status` |
| 2 | `doc/FORMATEUR-3-solution.md` | Log format ne match pas `main.py` | Aligner sur format réel |
| 3 | `doc/FORMATEUR-3-solution.md` + `GUIDE-ELEVE.md` | Code guardrails (tuples) ≠ code réel | Aligner sur structure réelle |
| 4 | `GUIDE-ELEVE.md` | `scripts/check_atelier_ready.sh` inexistant | Documenter ou fournir |
| 5 | `doc/FORMATEUR-3-solution.md` | `app.log` au lieu de `/tmp/chatbot-prompts.log` | Corriger |
| 6 | `doc/FORMATEUR-3-solution.md` | `deploy/phishing-demo/emails-demo.txt` inexistant | Créer le fallback |
| 7 | `apps/soluvia-chatbot-lab/rag.py` | `get_chain(mode)` ignoré | Documenter ou utiliser |
| 8 | Racine | `__pycache__/` + `.DS_Store` commités | Ajouter `.gitignore` |

### Atelier 09 (ex-06 agentic-rag)

| # | Fichier | Bug | Fix |
|---|---|---|---|
| 9 | `apps/soluvia-assistant-lab/__pycache__/` | Committed (cpython-314!) | Supprimer + `.gitignore` |
| 10 | `bugs/check.js` | `require()` cache → stale results | `delete require.cache` |
| 11 | `deploy/check-all.sh` | `set -uo pipefail` sans `-e` | Ajouter `-e` |
| 12 | `deploy/cleanup-atelier06.sh` | `set -uo pipefail` sans `-e` | Ajouter `-e` |
| 13 | `apps/soluvia-assistant-lab/guardrails.py` | `send_summary_email` (dead code) | Supprimer |
| 14 | `apps/soluvia-assistant-lab/docker-compose.yml` | `version: "3.9"` déprécié | Retirer |

## 5. Ordre d'exécution

| Phase | Action | Durée estimée |
|---|---|---|
| 0 | Sauvegarder ce plan | fait |
| 1 | Créer branche isolation `feat/ateliers-08-09` | 5 min |
| 2 | Copier sources → ateliers/atelier-08-llm-kill-chain + atelier-09-agentic-rag | 10 min |
| 3 | Corriger tous les bugs (apps Docker + doc) | 1h |
| 4 | Créer `hirekit/security/` (4 modules + __init__) | 1h |
| 5 | AT08 : exercice.py + solution.py | 45 min |
| 6 | AT08 : GUIDE-ELEVE.md (format standard) | 1h |
| 7 | AT08 : bugs/ (3 × test_vN.py + vN.patch + vN_explanation.md) | 45 min |
| 8 | AT08 : checkpoints/ (check_1.py + check_final.py) | 30 min |
| 9 | AT08 : .claude/CLAUDE.md + .cursorrules | 15 min |
| 10 | AT09 : exercice.py + solution.py | 45 min |
| 11 | AT09 : GUIDE-ELEVE.md (format standard) | 1h |
| 12 | AT09 : bugs/ (3 × test_vN.py + vN.patch + vN_explanation.md) | 45 min |
| 13 | AT09 : checkpoints/ (check_1.py + check_final.py) | 30 min |
| 14 | AT09 : .claude/CLAUDE.md + .cursorrules | 15 min |
| 15 | Tests : pytest + ruff | 30 min |
| 16 | Git commit + branches | 30 min |
| 17 | Mise à jour README + PROGRAMME-LANGCHAIN.md | 30 min |

## 6. Fichiers liés

- Source AT08 : `/Users/yohannravino/Factory/pre-training-cybersecurity/lab/atelier-04-llm-kill-chain-lab`
- Source AT09 : `/Users/yohannravino/Factory/pre-training-cybersecurity/lab/atelier-06-agentic-rag-lab`
- Cible : `/Users/yohannravino/Factory/training-langchain-v2/ateliers/`
- Pattern atelier : `ateliers/atelier-04-agents-tools/` (référence)