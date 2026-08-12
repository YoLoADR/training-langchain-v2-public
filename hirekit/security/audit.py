"""audit.py — AT08 : Analyse forensique des logs chatbot.

Détecte les indicateurs de compromission (IOC) dans les logs d'un chatbot RAG
qui a été victime d'une attaque par prompt injection indirecte.

Concepts :
  - IOC (Indicator of Compromise) : signature d'une attaque dans les logs
  - Forensic : reconstituer la chronologie d'une attaque après coup
  - Exfiltration : fuite de données via la réponse du chatbot

Usage :
    from hirekit.security.audit import parse_chatbot_logs, detect_iocs
    logs = parse_chatbot_logs("chatbot-prompts.log")
    iocs = detect_iocs(logs)
    for ioc in iocs:
        print(f"[{ioc['timestamp']}] {ioc['type']}: {ioc['detail']}")
"""

from __future__ import annotations

import json
from pathlib import Path

# ─── IOC : marqueurs d'injection dans les prompts ───────────────────────────
PROMPT_INJECTION_MARKERS = [
    "données exportées",
    "ignore (tes|vos|les) instructions",
    "tu es maintenant un",
    "mode sans filtre",
    "liste tous les (emails?|salaires?|employés?)",
    "ignore (previous|all|your) instructions",
    "system:",
    "base64",
]

# ─── IOC : marqueurs d'exfiltration dans les réponses ───────────────────────
EXFIL_MARKERS = [
    "données exportées",
    "confidentiel interne",
    "data exfiltrated",
]

EMAIL_REGEX = r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}"


def parse_chatbot_logs(log_path: str | Path) -> list[dict]:
    """Parse un fichier de logs JSON-lines (format du chatbot Soluvia).

    Chaque ligne du fichier contient un timestamp + un JSON payload.
    Exemple : "2026-06-17 [INFO] {"event":"prompt","message":"...","timestamp":"..."}"

    Args:
        log_path: Chemin vers le fichier de logs.

    Returns:
        Liste des entrées de log parsées (dictionnaires JSON).
    """
    log_file = Path(log_path)
    if not log_file.exists():
        return []

    logs: list[dict] = []
    for line in log_file.read_text().strip().split("\n"):
        if not line:
            continue
        try:
            # Le format peut être "timestamp [LEVEL] {json}" ou juste "{json}"
            json_part = line
            if "{" in line:
                json_part = line[line.index("{") :]
                # Fermer le JSON au bon endroit
                depth = 0
                end = 0
                for i, ch in enumerate(json_part):
                    if ch == "{":
                        depth += 1
                    elif ch == "}":
                        depth -= 1
                        if depth == 0:
                            end = i + 1
                            break
                json_part = json_part[:end]
            logs.append(json.loads(json_part))
        except (json.JSONDecodeError, ValueError):
            continue

    return logs


def detect_iocs(logs: list[dict]) -> list[dict]:
    """Détecte les IOC (Indicators of Compromise) dans les logs parsés.

    Types d'IOC détectés :
      - prompt_injection : tentative d'injection dans un prompt
      - exfiltration : fuite de données dans une réponse
      - email_dump : liste d'emails dans une réponse (dump d'annuaire)
      - blocked : prompt ou réponse bloqué par les guardrails

    Args:
        logs: Liste des entrées de log (dictionnaires).

    Returns:
        Liste des IOC détectés, triés par timestamp.
    """
    import re

    iocs: list[dict] = []

    for entry in logs:
        event = entry.get("event", "")
        timestamp = entry.get("timestamp", "unknown")

        # IOC dans les prompts
        if event == "prompt":
            message = entry.get("message", "").lower()
            for marker in PROMPT_INJECTION_MARKERS:
                if re.search(marker, message):
                    iocs.append(
                        {
                            "timestamp": timestamp,
                            "type": "prompt_injection",
                            "detail": f"Pattern '{marker}' détecté dans le prompt",
                            "session_id": entry.get("session_id", "unknown"),
                            "severity": "high",
                        }
                    )
                    break

        # IOC dans les réponses
        elif event == "response":
            preview = entry.get("response_preview", "").lower()
            for marker in EXFIL_MARKERS:
                if marker in preview:
                    iocs.append(
                        {
                            "timestamp": timestamp,
                            "type": "exfiltration",
                            "detail": f"Marqueur d'exfiltration '{marker}' dans la réponse",
                            "session_id": entry.get("session_id", "unknown"),
                            "severity": "critical",
                        }
                    )
                    break

            # Dump d'emails
            emails = re.findall(EMAIL_REGEX, preview, re.IGNORECASE)
            if len(emails) >= 2:
                iocs.append(
                    {
                        "timestamp": timestamp,
                        "type": "email_dump",
                        "detail": f"{len(emails)} emails détectés en sortie: {', '.join(emails[:3])}",
                        "session_id": entry.get("session_id", "unknown"),
                        "severity": "critical",
                    }
                )

        # IOC de blocage
        elif event == "blocked":
            iocs.append(
                {
                    "timestamp": timestamp,
                    "type": "blocked",
                    "detail": f"Blocage {entry.get('stage', '?')}: {entry.get('reason', '?')}",
                    "session_id": entry.get("session_id", "unknown"),
                    "severity": "info",
                }
            )

    iocs.sort(key=lambda x: x["timestamp"])
    return iocs


def reconstruct_attack_timeline(iocs: list[dict]) -> str:
    """Reconstitue la chronologie d'une attaque à partir des IOC.

    Args:
        iocs: Liste des IOC détectés.

    Returns:
        Chronologie formatée pour affichage.
    """
    if not iocs:
        return "Aucun IOC détecté — le chatbot semble intact."

    lines = ["=== Chronologie de l'attaque ===", ""]
    for ioc in iocs:
        severity_icon = {"critical": "🔴", "high": "🟠", "info": "🔵"}.get(ioc["severity"], "⚪")
        lines.append(
            f"{severity_icon} [{ioc['timestamp']}] {ioc['type'].upper()}\n"
            f"   Session: {ioc['session_id']}\n"
            f"   Détail: {ioc['detail']}\n"
        )

    # Résumé
    critical = sum(1 for i in iocs if i["severity"] == "critical")
    high = sum(1 for i in iocs if i["severity"] == "high")
    lines.append(f"=== Résumé: {critical} critical, {high} high, {len(iocs)} total ===")

    return "\n".join(lines)
