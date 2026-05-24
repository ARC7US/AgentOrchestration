"""Tests for CLI output mode validation."""

import pytest
from unittest.mock import patch
from src.cli.main import cli, VALID_OUTPUT_MODES


class TestCLIOutputModes:
    """Test that CLI rejects unsupported output modes."""

    def test_valid_output_text(self):
        """Test that 'text' output mode is accepted."""
        with patch("sys.argv", ["ao", "--output", "text", "status"]):
            # Should not raise SystemExit with code 2 (argument error)
            cli()

    def test_valid_output_json(self):
        """Test that 'json' output mode is accepted."""
        with patch("sys.argv", ["ao", "--output", "json", "status"]):
            cli()

    def test_valid_output_table(self):
        """Test that 'table' output mode is accepted."""
        with patch("sys.argv", ["ao", "--output", "table", "status"]):
            cli()

    def test_invalid_output_mode_rejected(self):
        """Test that unsupported output mode is rejected."""
        with patch("sys.argv", ["ao", "--output", "yaml", "status"]):
            with pytest.raises(SystemExit) as exc_info:
                cli()
            assert exc_info.value.code == 2

    def test_invalid_output_csv_rejected(self):
        """Test that 'csv' output mode is rejected."""
        with patch("sys.argv", ["ao", "--output", "csv", "status"]):
            with pytest.raises(SystemExit) as exc_info:
                cli()
            assert exc_info.value.code == 2

    def test_invalid_output_xml_rejected(self):
        """Test that 'xml' output mode is rejected."""
        with patch("sys.argv", ["ao", "--output", "xml", "status"]):
            with pytest.raises(SystemExit) as exc_info:
                cli()
            assert exc_info.value.code == 2

    def test_default_output_mode_is_text(self):
        """Test that default output mode is 'text'."""
        with patch("sys.argv", ["ao", "status"]):
            # Should not raise argument error
            cli()

    def test_valid_output_modes_constant(self):
        """Test that VALID_OUTPUT_MODES contains expected values."""
        assert "text" in VALID_OUTPUT_MODES
        assert "json" in VALID_OUTPUT_MODES
        assert "table" in VALID_OUTPUT_MODES
        assert len(VALID_OUTPUT_MODES) == 3
