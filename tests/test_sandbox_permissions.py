"""Tests for AgentSandbox restrictive directory permissions."""

import os
import sys
import stat
import pytest
from src.agent.sandbox import AgentSandbox


class TestAgentSandboxPermissions:
    """Test that sandbox directories have restrictive permissions."""

    def setup_method(self):
        self.sandbox = AgentSandbox()

    def teardown_method(self):
        self.sandbox.cleanup_all()

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX permissions not applicable on Windows")
    def test_sandbox_directory_owner_only(self):
        """Test that sandbox directory has owner-only permissions (0o700)."""
        path = self.sandbox.create("test-agent")
        mode = stat.S_IMODE(os.stat(path).st_mode)
        assert mode == 0o700, f"Expected 0o700, got {oct(mode)}"

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX permissions not applicable on Windows")
    def test_sandbox_no_group_permissions(self):
        """Test that sandbox directory has no group permissions."""
        path = self.sandbox.create("test-agent")
        mode = stat.S_IMODE(os.stat(path).st_mode)
        assert not (mode & stat.S_IRWXG), "Group permissions should be zero"

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX permissions not applicable on Windows")
    def test_sandbox_no_other_permissions(self):
        """Test that sandbox directory has no other permissions."""
        path = self.sandbox.create("test-agent")
        mode = stat.S_IMODE(os.stat(path).st_mode)
        assert not (mode & stat.S_IRWXO), "Other permissions should be zero"

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX permissions not applicable on Windows")
    def test_sandbox_owner_read_write_execute(self):
        """Test that sandbox directory has owner read, write, execute."""
        path = self.sandbox.create("test-agent")
        mode = stat.S_IMODE(os.stat(path).st_mode)
        assert mode & stat.S_IRUSR, "Owner should have read permission"
        assert mode & stat.S_IWUSR, "Owner should have write permission"
        assert mode & stat.S_IXUSR, "Owner should have execute permission"

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX permissions not applicable on Windows")
    def test_multiple_sandboxes_have_restrictive_permissions(self):
        """Test that multiple sandboxes all have restrictive permissions."""
        for i in range(3):
            path = self.sandbox.create(f"agent-{i}")
            mode = stat.S_IMODE(os.stat(path).st_mode)
            assert mode == 0o700, f"Agent {i}: Expected 0o700, got {oct(mode)}"

    def test_sandbox_creation_succeeds(self):
        """Test that sandbox creation succeeds on all platforms."""
        path = self.sandbox.create("test-agent")
        assert path.exists()
        assert path.is_dir()
