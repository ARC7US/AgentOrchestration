"""Tests for OrchestratorClient API key validation."""

import pytest
import os
from unittest.mock import patch
from src.sdk.client import OrchestratorClient


class TestOrchestratorClientApiKey:
    """Test API key validation in OrchestratorClient."""

    def test_init_with_api_key(self):
        """Test that client initializes with valid API key."""
        client = OrchestratorClient(api_key="test-key-123")
        assert client.api_key == "test-key-123"

    def test_init_with_env_var(self):
        """Test that client reads API key from environment variable."""
        with patch.dict(os.environ, {"AO_API_KEY": "env-key-456"}):
            client = OrchestratorClient()
            assert client.api_key == "env-key-456"

    def test_init_without_api_key_raises_error(self):
        """Test that client raises ValueError when no API key is provided."""
        with patch.dict(os.environ, {}, clear=True):
            with pytest.raises(ValueError, match="API key is required"):
                OrchestratorClient()

    def test_init_with_empty_api_key_raises_error(self):
        """Test that client raises ValueError when empty API key is provided."""
        with pytest.raises(ValueError, match="API key is required"):
            OrchestratorClient(api_key="")

    def test_init_with_none_api_key_raises_error(self):
        """Test that client raises ValueError when None API key is provided."""
        with patch.dict(os.environ, {}, clear=True):
            with pytest.raises(ValueError, match="API key is required"):
                OrchestratorClient(api_key=None)

    def test_init_with_custom_base_url(self):
        """Test that client initializes with custom base URL."""
        client = OrchestratorClient(
            base_url="http://localhost:8080",
            api_key="test-key"
        )
        assert client.base_url == "http://localhost:8080"

    def test_init_with_default_base_url(self):
        """Test that client uses default base URL."""
        with patch.dict(os.environ, {"AO_API_KEY": "test-key"}):
            client = OrchestratorClient()
            assert client.base_url == "https://api.agent-orchestrator.io"

    def test_init_with_env_base_url(self):
        """Test that client reads base URL from environment variable."""
        with patch.dict(os.environ, {
            "AO_API_KEY": "test-key",
            "AO_API_URL": "http://custom-url.com"
        }):
            client = OrchestratorClient()
            assert client.base_url == "http://custom-url.com"
