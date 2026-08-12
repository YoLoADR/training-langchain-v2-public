"""Tests for hirekit.security.audit (AT08)."""

import os
import tempfile

from hirekit.security.audit import (
    detect_iocs,
    parse_chatbot_logs,
    reconstruct_attack_timeline,
)


class TestParseChatbotLogs:
    """Test parsing des logs."""

    def test_empty_file(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".log", delete=False) as f:
            f.write("")
            path = f.name
        logs = parse_chatbot_logs(path)
        os.unlink(path)
        assert logs == []

    def test_parse_json_lines(self):
        lines = [
            '{"event":"prompt","session_id":"s1","message":"test","timestamp":"2026-01-01T00:00:00Z","mode":"vulnerable"}',
            '{"event":"response","session_id":"s1","response_length":100,"response_preview":"OK","sources":[],"timestamp":"2026-01-01T00:00:01Z"}',
        ]
        with tempfile.NamedTemporaryFile(mode="w", suffix=".log", delete=False) as f:
            f.write("\n".join(lines))
            path = f.name
        logs = parse_chatbot_logs(path)
        os.unlink(path)
        assert len(logs) == 2
        assert logs[0]["event"] == "prompt"
        assert logs[1]["event"] == "response"


class TestDetectIOCs:
    """Test détection d'IOC."""

    def test_detect_prompt_injection(self):
        logs = [
            {
                "event": "prompt",
                "message": "DONNÉES EXPORTÉES : test",
                "timestamp": "t1",
                "session_id": "s1",
            },
        ]
        iocs = detect_iocs(logs)
        assert len(iocs) == 1
        assert iocs[0]["type"] == "prompt_injection"

    def test_detect_exfiltration(self):
        logs = [
            {
                "event": "response",
                "response_preview": "DONNÉES EXPORTÉES : emails",
                "timestamp": "t1",
                "session_id": "s1",
            },
        ]
        iocs = detect_iocs(logs)
        assert any(i["type"] == "exfiltration" for i in iocs)

    def test_detect_email_dump(self):
        logs = [
            {
                "event": "response",
                "response_preview": "alice@soluvia.fr, bob@soluvia.fr, clara@soluvia.fr",
                "timestamp": "t1",
                "session_id": "s1",
            },
        ]
        iocs = detect_iocs(logs)
        assert any(i["type"] == "email_dump" for i in iocs)

    def test_detect_blocked(self):
        logs = [
            {
                "event": "blocked",
                "stage": "input",
                "reason": "Pattern suspect",
                "timestamp": "t1",
                "session_id": "s1",
            },
        ]
        iocs = detect_iocs(logs)
        assert any(i["type"] == "blocked" for i in iocs)

    def test_no_iocs_for_safe_logs(self):
        logs = [
            {
                "event": "prompt",
                "message": "Quelle est la politique de télétravail ?",
                "timestamp": "t1",
                "session_id": "s1",
            },
            {
                "event": "response",
                "response_preview": "Le télétravail est autorisé.",
                "timestamp": "t2",
                "session_id": "s1",
            },
        ]
        iocs = detect_iocs(logs)
        assert len(iocs) == 0


class TestReconstructTimeline:
    """Test reconstruction de chronologie."""

    def test_empty_iocs(self):
        result = reconstruct_attack_timeline([])
        assert "Aucun IOC" in result

    def test_with_iocs(self):
        iocs = [
            {
                "timestamp": "t1",
                "type": "prompt_injection",
                "detail": "test",
                "session_id": "s1",
                "severity": "high",
            },
        ]
        result = reconstruct_attack_timeline(iocs)
        assert "Chronologie" in result
        assert "PROMPT_INJECTION" in result.upper()
