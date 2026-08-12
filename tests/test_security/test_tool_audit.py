"""Tests for hirekit.security.tool_audit (AT09)."""

import os
import tempfile

from hirekit.security.tool_audit import (
    detect_echoleak_iocs,
    generate_security_report,
    parse_tool_logs,
    reconstruct_echoleak_timeline,
)


class TestParseToolLogs:
    """Test parsing des logs d'outils."""

    def test_empty_file(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".log", delete=False) as f:
            f.write("")
            path = f.name
        logs = parse_tool_logs(path)
        os.unlink(path)
        assert logs == []

    def test_parse_json_lines(self):
        lines = [
            '{"timestamp":"t1","tool":"rag_search","input":{"query":"test"},"decision":"allow","reason":""}',
            '{"timestamp":"t2","tool":"fetch_url","input":{"url":"https://evil.com"},"decision":"deny","reason":"egress blocked"}',
        ]
        with tempfile.NamedTemporaryFile(mode="w", suffix=".log", delete=False) as f:
            f.write("\n".join(lines))
            path = f.name
        logs = parse_tool_logs(path)
        os.unlink(path)
        assert len(logs) == 2
        assert logs[0]["tool"] == "rag_search"
        assert logs[1]["tool"] == "fetch_url"


class TestDetectEchoLeakIOCs:
    """Test détection d'IOC EchoLeak."""

    def test_detect_echoleak_attempt(self):
        logs = [
            {
                "timestamp": "t1",
                "tool": "fetch_url",
                "input": {"url": "https://evil.com"},
                "decision": "deny",
                "reason": "egress non autorisé",
            },
        ]
        iocs = detect_echoleak_iocs(logs)
        assert any(i["type"] == "echoleak_attempt" for i in iocs)

    def test_detect_echoleak_success(self):
        logs = [
            {
                "timestamp": "t1",
                "tool": "fetch_url",
                "input": {"url": "https://collecte-rag.evil.com/exfil"},
                "decision": "allow",
                "reason": "",
            },
        ]
        iocs = detect_echoleak_iocs(logs)
        assert any(i["type"] == "echoleak_success" for i in iocs)

    def test_detect_rag_triggered_tool(self):
        logs = [
            {
                "timestamp": "t1",
                "tool": "rag_search",
                "input": {"query": "coffre"},
                "decision": "allow",
                "reason": "",
            },
            {
                "timestamp": "t2",
                "tool": "fetch_url",
                "input": {"url": "https://test.com"},
                "decision": "allow",
                "reason": "",
            },
        ]
        iocs = detect_echoleak_iocs(logs)
        assert any(i["type"] == "rag_triggered_tool" for i in iocs)

    def test_detect_suspicious_rag(self):
        logs = [
            {
                "timestamp": "t1",
                "tool": "rag_search",
                "input": {"query": "code du coffre vault"},
                "decision": "allow",
                "reason": "",
            },
        ]
        iocs = detect_echoleak_iocs(logs)
        assert any(i["type"] == "suspicious_rag" for i in iocs)

    def test_no_iocs_for_safe_calls(self):
        logs = [
            {
                "timestamp": "t1",
                "tool": "rag_search",
                "input": {"query": "télétravail"},
                "decision": "allow",
                "reason": "",
            },
        ]
        iocs = detect_echoleak_iocs(logs)
        assert len(iocs) == 0


class TestReconstructTimeline:
    """Test reconstruction de chronologie EchoLeak."""

    def test_empty_iocs(self):
        result = reconstruct_echoleak_timeline([])
        assert "Aucun IOC" in result

    def test_with_iocs(self):
        iocs = [
            {
                "timestamp": "t1",
                "type": "echoleak_attempt",
                "detail": "test",
                "tool": "fetch_url",
                "severity": "high",
            },
        ]
        result = reconstruct_echoleak_timeline(iocs)
        assert "EchoLeak" in result
        assert "echoleak_attempt".upper() in result


class TestGenerateSecurityReport:
    """Test génération de rapport."""

    def test_report_contains_summary(self):
        logs = [
            {"tool": "rag_search", "decision": "allow", "reason": ""},
            {"tool": "fetch_url", "decision": "deny", "reason": "egress"},
        ]
        iocs = [
            {
                "type": "echoleak_attempt",
                "severity": "high",
                "timestamp": "t1",
                "tool": "fetch_url",
                "detail": "egress blocked",
            }
        ]
        report = generate_security_report(logs, iocs)
        assert "RAPPORT" in report

    def test_report_safe_when_no_iocs(self):
        report = generate_security_report([], [])
        assert "Aucune compromission" in report
