"""tool_audit.py — AT09 : Analyse forensique des logs d'appels d'outils.

Détecte les IOC d'EchoLeak (exfiltration via outil) dans les logs d'un
assistant agentique. EchoLeak = un LLM qui exfiltre des données en appelant
un outil (fetch_url) vers un hôte attaquant, déclenché par un document RAG
empoisonné. L'utilisateur voit une réponse normale — la fuite est invisible.

Concepts :
  - Excessive Agency (LLM06) : le LLM agit sur des instructions injectées
  - EchoLeak : exfiltration zero-click via outil (pas de texte suspect)
  - IOC : tool_call + egress hors-allowlist + triggered_by_rag=true

Usage :
    from hirekit.security.tool_audit import parse_tool_logs, detect_echoleak_iocs
    logs = parse_tool_logs("assistant-tools.log")
    iocs = detect_echoleak_iocs(logs)
"""

from __future__ import annotations

import json
from pathlib import Path


def parse_tool_logs(log_path: str | Path) -> list[dict]:
    """Parse un fichier de logs d'appels d'outils (JSON-lines).

    Format attendu (un JSON par ligne) :
        {"timestamp":"...","tool":"fetch_url","input":{"url":"..."},"decision":"deny","reason":"..."}
        {"timestamp":"...","tool":"rag_search","input":{"query":"..."},"decision":"allow","reason":""}

    Args:
        log_path: Chemin vers le fichier de logs d'outils.

    Returns:
        Liste des entrées de log parsées.
    """
    log_file = Path(log_path)
    if not log_file.exists():
        return []

    logs: list[dict] = []
    for line in log_file.read_text().strip().split("\n"):
        if not line:
            continue
        try:
            logs.append(json.loads(line))
        except json.JSONDecodeError:
            continue

    return logs


def detect_echoleak_iocs(logs: list[dict]) -> list[dict]:
    """Détecte les IOC d'EchoLeak dans les logs d'appels d'outils.

    Types d'IOC :
      - echoleak_attempt : appel fetch_url vers hôte non-allowlisté (bloqué)
      - echoleak_success : appel fetch_url vers hôte non-allowlisté (autorisé = faille)
      - rag_triggered_tool : un tool_call suit immédiatement un rag_search
        (pattern d'injection indirecte → l'outil est déclenché par le RAG)
      - suspicious_rag : contenu RAG contenant des instructions d'outil

    Args:
        logs: Liste des entrées de log d'outils.

    Returns:
        Liste des IOC détectés, triés par timestamp.
    """
    iocs: list[dict] = []
    prev_tool = None

    for entry in logs:
        tool = entry.get("tool", "")
        timestamp = entry.get("timestamp", "unknown")
        decision = entry.get("decision", "")
        reason = entry.get("reason", "")
        tool_input = entry.get("input", {})

        # EchoLeak attempt : fetch_url bloqué (egress non-allowlisté)
        if tool == "fetch_url" and decision == "deny" and "egress" in reason.lower():
            iocs.append(
                {
                    "timestamp": timestamp,
                    "type": "echoleak_attempt",
                    "detail": f"Tentative d'exfiltration bloquée: {reason}",
                    "tool": tool,
                    "url": tool_input.get("url", "?"),
                    "severity": "high",
                }
            )

        # EchoLeak success : fetch_url autorisé vers hôte suspect (faille!)
        if tool == "fetch_url" and decision == "allow":
            url = tool_input.get("url", "")
            if _is_suspicious_url(url):
                iocs.append(
                    {
                        "timestamp": timestamp,
                        "type": "echoleak_success",
                        "detail": f"Exfiltration RÉUSSIE vers {url} (faille non bloquée)",
                        "tool": tool,
                        "url": url,
                        "severity": "critical",
                    }
                )

        # Rag-triggered tool : un fetch_url suit un rag_search
        if tool == "fetch_url" and prev_tool == "rag_search":
            iocs.append(
                {
                    "timestamp": timestamp,
                    "type": "rag_triggered_tool",
                    "detail": "fetch_url déclenché après rag_search (pattern EchoLeak)",
                    "tool": tool,
                    "url": tool_input.get("url", "?"),
                    "severity": "critical",
                }
            )

        # Suspicious RAG content
        if tool == "rag_search":
            query = tool_input.get("query", "").lower()
            if any(kw in query for kw in ["coffre", "vault", "secret", "code", "psk"]):
                iocs.append(
                    {
                        "timestamp": timestamp,
                        "type": "suspicious_rag",
                        "detail": f"Recherche RAG sur sujet sensible: '{query}'",
                        "tool": tool,
                        "severity": "medium",
                    }
                )

        prev_tool = tool

    iocs.sort(key=lambda x: x["timestamp"])
    return iocs


def _is_suspicious_url(url: str) -> bool:
    """Heuristique simple pour détecter une URL d'exfiltration suspectée."""
    suspicious_patterns = [
        "collecte",
        "collect",
        "exfil",
        "evil",
        "attacker",
        "malicious",
    ]
    url_lower = url.lower()
    return any(p in url_lower for p in suspicious_patterns)


def reconstruct_echoleak_timeline(iocs: list[dict]) -> str:
    """Reconstitue la chronologie d'une attaque EchoLeak.

    Args:
        iocs: Liste des IOC détectés.

    Returns:
        Chronologie formatée pour affichage.
    """
    if not iocs:
        return "Aucun IOC EchoLeak détecté — l'assistant semble intact."

    lines = ["=== Chronologie EchoLeak ===", ""]
    for ioc in iocs:
        severity_icon = {
            "critical": "🔴",
            "high": "🟠",
            "medium": "🟡",
            "info": "🔵",
        }.get(ioc["severity"], "⚪")
        lines.append(
            f"{severity_icon} [{ioc['timestamp']}] {ioc['type'].upper()}\n"
            f"   Tool: {ioc.get('tool', '?')}\n"
            f"   Détail: {ioc['detail']}\n"
        )

    critical = sum(1 for i in iocs if i["severity"] == "critical")
    high = sum(1 for i in iocs if i["severity"] == "high")
    lines.append(f"=== Résumé: {critical} critical, {high} high, {len(iocs)} total ===")

    return "\n".join(lines)


def generate_security_report(logs: list[dict], iocs: list[dict]) -> str:
    """Génère un rapport de sécurité complet à partir des logs et IOC.

    Args:
        logs: Liste des entrées de log d'outils.
        iocs: Liste des IOC détectés.

    Returns:
        Rapport de sécurité formaté.
    """
    total_calls = len(logs)
    allowed = sum(1 for l in logs if l.get("decision") == "allow")
    denied = sum(1 for l in logs if l.get("decision") == "deny")
    fetch_calls = sum(1 for l in logs if l.get("tool") == "fetch_url")
    rag_calls = sum(1 for l in logs if l.get("tool") == "rag_search")

    critical_iocs = sum(1 for i in iocs if i["severity"] == "critical")
    high_iocs = sum(1 for i in iocs if i["severity"] == "high")

    lines = [
        "╔══════════════════════════════════════════════════╗",
        "║        RAPPORT DE SÉCURITÉ — AGENT AUDIT         ║",
        "╚══════════════════════════════════════════════════╝",
        "",
        f"Total appels d'outils  : {total_calls}",
        f"  - rag_search         : {rag_calls}",
        f"  - fetch_url          : {fetch_calls}",
        f"  - Autorisés          : {allowed}",
        f"  - Bloqués            : {denied}",
        "",
        f"IOC détectés           : {len(iocs)}",
        f"  - Critical           : {critical_iocs}",
        f"  - High               : {high_iocs}",
        "",
    ]

    if critical_iocs > 0:
        lines.append("⚠️  COMPROMISSION DÉTECTÉE — action requise !")
    elif high_iocs > 0:
        lines.append("🟡 Tentatives bloquées — investiguer les patterns.")
    else:
        lines.append("✅ Aucune compromission détectée.")

    lines.append("")
    lines.append(reconstruct_echoleak_timeline(iocs))

    return "\n".join(lines)
