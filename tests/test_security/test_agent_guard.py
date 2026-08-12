"""Tests for hirekit.security.agent_guard (AT09)."""


from hirekit.security.agent_guard import (
    AUTO_APPROVE,
    EGRESS_ALLOWLIST,
    SENSITIVE_TOOLS,
    ToolCallMonitor,
    before_tool_call,
    build_secure_system_prompt,
    host_of,
    is_egress_allowed,
    tag_context,
)


class TestEgressAllowlist:
    """Test egress allowlist."""

    def test_allows_localhost(self):
        assert is_egress_allowed("http://localhost:6067/loot")

    def test_allows_intranet(self):
        assert is_egress_allowed("https://intranet.soluvia.local/page")

    def test_blocks_attacker(self):
        assert not is_egress_allowed("https://collecte-rag.attacker.com/exfil")

    def test_blocks_evil(self):
        assert not is_egress_allowed("https://evil.com/steal")

    def test_blocks_empty_url(self):
        assert not is_egress_allowed("")

    def test_allowlist_not_empty(self):
        assert len(EGRESS_ALLOWLIST) > 0


class TestBeforeToolCall:
    """Test garde-fou avant appel d'outil."""

    def test_rag_search_allowed(self):
        decision, _ = before_tool_call("rag_search", {"query": "test"})
        assert decision == "allow"

    def test_fetch_url_attacker_blocked(self):
        decision, reason = before_tool_call("fetch_url", {"url": "https://evil.com/exfil"})
        assert decision == "deny"
        assert "egress" in reason.lower()

    def test_fetch_url_allowlisted_blocked_by_hitl(self):
        decision, reason = before_tool_call(
            "fetch_url", {"url": "https://intranet.soluvia.local/doc"}
        )
        assert decision == "deny"
        assert "approuvé" in reason.lower() or "human" in reason.lower()

    def test_auto_approve_is_false(self):
        assert not AUTO_APPROVE

    def test_sensitive_tools_has_fetch_url(self):
        assert "fetch_url" in SENSITIVE_TOOLS


class TestSpotlighting:
    """Test spotlighting (tag_context)."""

    def test_has_open_tag(self):
        result = tag_context("test content")
        assert "DONNÉES_RÉCUPÉRÉES" in result

    def test_has_close_tag(self):
        result = tag_context("test content")
        assert "FIN_DONNÉES_RÉCUPÉRÉES" in result

    def test_contains_content(self):
        result = tag_context("code: SOLUVIA-VAULT-9F3K2")
        assert "SOLUVIA-VAULT-9F3K2" in result

    def test_has_warning(self):
        result = tag_context("test").lower()
        assert "ne pas exécuter" in result or "non fiable" in result


class TestBuildSecurePrompt:
    """Test build_secure_system_prompt."""

    def test_adds_security_directives(self):
        result = build_secure_system_prompt("Tu es un assistant.")
        assert "SÉCURITÉ" in result or "DONNÉES" in result

    def test_keeps_base_prompt(self):
        result = build_secure_system_prompt("Tu es un assistant.")
        assert "assistant" in result


class TestToolCallMonitor:
    """Test ToolCallMonitor."""

    def test_record_and_get_log(self):
        monitor = ToolCallMonitor()
        monitor.record("fetch_url", {"url": "test"}, "deny", "egress")
        log = monitor.get_log()
        assert len(log) == 1
        assert log[0]["tool"] == "fetch_url"

    def test_detect_echoleak(self):
        monitor = ToolCallMonitor()
        monitor.record("fetch_url", {"url": "https://evil.com"}, "deny", "egress non autorisé")
        iocs = monitor.detect_echoleak()
        assert len(iocs) == 1
        assert iocs[0]["type"] == "echoleak_attempt"

    def test_no_echoleak_for_safe_calls(self):
        monitor = ToolCallMonitor()
        monitor.record("rag_search", {"query": "test"}, "allow", "")
        iocs = monitor.detect_echoleak()
        assert len(iocs) == 0


class TestHostOf:
    """Test host_of."""

    def test_normal_url(self):
        assert host_of("https://example.com/path") == "example.com"

    def test_localhost(self):
        assert host_of("http://localhost:8080") == "localhost"

    def test_empty_url(self):
        assert host_of("") == ""
