"""Tests for AgentSandbox safe_child_path helper."""

import pytest
import tempfile
from pathlib import Path
from src.agent.sandbox import AgentSandbox, ResourceLimits


class TestAgentSandboxSafeChildPath:
    """Test safe_child_path method for path validation."""

    def setup_method(self):
        self.sandbox = AgentSandbox()
        self.agent_id = "test-agent"
        self.sandbox.create(self.agent_id)

    def teardown_method(self):
        self.sandbox.cleanup_all()

    def test_safe_child_path_valid(self):
        """Test that valid child paths are accepted and stay within sandbox."""
        sandbox_path = self.sandbox.get_path(self.agent_id).resolve()
        path = self.sandbox.safe_child_path(self.agent_id, "data/file.txt")
        assert str(path).startswith(str(sandbox_path))

    def test_safe_child_path_nested(self):
        """Test that nested child paths are accepted and stay within sandbox."""
        sandbox_path = self.sandbox.get_path(self.agent_id).resolve()
        path = self.sandbox.safe_child_path(self.agent_id, "a/b/c/file.txt")
        assert str(path).startswith(str(sandbox_path))

    def test_safe_child_path_dot(self):
        """Test that '.' path is accepted."""
        path = self.sandbox.safe_child_path(self.agent_id, ".")
        assert path == self.sandbox.get_path(self.agent_id).resolve()

    def test_safe_child_path_nonexistent_agent(self):
        """Test that non-existent agent raises ValueError."""
        with pytest.raises(ValueError, match="No sandbox found for agent"):
            self.sandbox.safe_child_path("nonexistent", "file.txt")

    def test_safe_child_path_traversal_dot_dot(self):
        """Test that '..' traversal is rejected."""
        with pytest.raises(ValueError, match="Path traversal detected"):
            self.sandbox.safe_child_path(self.agent_id, "../escape.txt")

    def test_safe_child_path_traversal_deep(self):
        """Test that deep '..' traversal is rejected."""
        with pytest.raises(ValueError, match="Path traversal detected"):
            self.sandbox.safe_child_path(self.agent_id, "a/b/c/../../../../escape.txt")

    def test_safe_child_path_traversal_absolute(self):
        """Test that absolute paths are rejected."""
        with pytest.raises(ValueError, match="Path traversal detected"):
            self.sandbox.safe_child_path(self.agent_id, "/etc/passwd")

    def test_safe_child_path_traversal_windows(self):
        """Test that Windows absolute paths are rejected."""
        with pytest.raises(ValueError, match="Path traversal detected"):
            self.sandbox.safe_child_path(self.agent_id, "C:\\Windows\\System32")

    def test_safe_child_path_returns_resolved_path(self):
        """Test that returned path is resolved."""
        path = self.sandbox.safe_child_path(self.agent_id, "./data/../file.txt")
        assert ".." not in str(path)

    def test_safe_child_path_preserves_sandbox_root(self):
        """Test that valid paths stay within sandbox root."""
        sandbox_path = self.sandbox.get_path(self.agent_id).resolve()
        child_path = self.sandbox.safe_child_path(self.agent_id, "subdir/file.txt")
        assert str(child_path).startswith(str(sandbox_path))
