"""Tests for OrchestratorClient 204 No Content handling."""

import pytest
from unittest.mock import patch, MagicMock
from src.sdk.client import OrchestratorClient


class TestOrchestratorClient204:
    """Test that 204 responses are handled without JSON decoding."""

    def setup_method(self):
        self.client = OrchestratorClient(api_key="test-key")

    def test_204_returns_empty_dict(self):
        """Test that 204 No Content returns empty dict."""
        mock_resp = MagicMock()
        mock_resp.read.return_value = b""
        mock_resp.status = 204
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)

        with patch("src.sdk.client.urlopen", return_value=mock_resp):
            result = self.client._request("DELETE", "/agents/test-id")
            assert result == {}

    def test_empty_body_returns_empty_dict(self):
        """Test that empty response body returns empty dict."""
        mock_resp = MagicMock()
        mock_resp.read.return_value = b""
        mock_resp.status = 200
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)

        with patch("src.sdk.client.urlopen", return_value=mock_resp):
            result = self.client._request("DELETE", "/agents/test-id")
            assert result == {}

    def test_normal_json_response_still_works(self):
        """Test that normal JSON responses are still parsed correctly."""
        mock_resp = MagicMock()
        mock_resp.read.return_value = b'{"id": "test-id", "status": "deleted"}'
        mock_resp.status = 200
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)

        with patch("src.sdk.client.urlopen", return_value=mock_resp):
            result = self.client._request("DELETE", "/agents/test-id")
            assert result == {"id": "test-id", "status": "deleted"}

    def test_delete_agent_handles_204(self):
        """Test that delete_agent handles 204 response gracefully."""
        mock_resp = MagicMock()
        mock_resp.read.return_value = b""
        mock_resp.status = 204
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)

        with patch("src.sdk.client.urlopen", return_value=mock_resp):
            result = self.client.delete_agent("test-id")
            assert result == {}

    def test_stop_agent_handles_204(self):
        """Test that stop_agent handles 204 response gracefully."""
        mock_resp = MagicMock()
        mock_resp.read.return_value = b""
        mock_resp.status = 204
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)

        with patch("src.sdk.client.urlopen", return_value=mock_resp):
            result = self.client.stop_agent("test-id")
            assert result == {}
