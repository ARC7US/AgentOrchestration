"""Tests for BaseAgent cleanup on setup failure."""

import asyncio
import pytest
from src.sdk.agent import BaseAgent


class FailingSetupAgent(BaseAgent):
    """Agent that fails during setup."""

    def __init__(self, agent_id: str, name: str):
        super().__init__(agent_id, name)
        self.cleanup_called = False
        self.setup_called = False

    async def setup(self):
        self.setup_called = True
        raise RuntimeError("Setup failed")

    async def handle_task(self, task):
        return None

    async def cleanup(self):
        self.cleanup_called = True


class SuccessfulAgent(BaseAgent):
    """Agent that succeeds normally."""

    def __init__(self, agent_id: str, name: str):
        super().__init__(agent_id, name)
        self.cleanup_called = False
        self.setup_called = False

    async def setup(self):
        self.setup_called = True

    async def handle_task(self, task):
        return None

    async def cleanup(self):
        self.cleanup_called = True


class TestBaseAgentCleanup:
    """Test that cleanup runs even when setup fails."""

    def test_cleanup_runs_when_setup_fails(self):
        """Test that cleanup is called even if setup raises an exception."""
        agent = FailingSetupAgent("test-id", "test-agent")

        async def run():
            await agent.run()

        with pytest.raises(RuntimeError, match="Setup failed"):
            asyncio.run(run())
        assert agent.cleanup_called

    def test_setup_called_before_failure(self):
        """Test that setup was attempted before failure."""
        agent = FailingSetupAgent("test-id", "test-agent")

        async def run():
            await agent.run()

        with pytest.raises(RuntimeError):
            asyncio.run(run())
        assert agent.setup_called

    def test_cleanup_runs_on_normal_stop(self):
        """Test that cleanup runs when agent stops normally."""
        agent = SuccessfulAgent("test-id", "test-agent")

        async def run_and_stop():
            task = asyncio.create_task(agent.run())
            await asyncio.sleep(0.1)
            agent.stop()
            await task

        asyncio.run(run_and_stop())
        assert agent.cleanup_called
        assert agent.setup_called

    def test_cleanup_runs_on_cancel(self):
        """Test that cleanup runs when agent is cancelled."""
        agent = SuccessfulAgent("test-id", "test-agent")

        async def run_and_cancel():
            task = asyncio.create_task(agent.run())
            await asyncio.sleep(0.1)
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass

        asyncio.run(run_and_cancel())
        assert agent.cleanup_called
