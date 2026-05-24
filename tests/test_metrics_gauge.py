"""Tests for MetricsCollector gauge validation."""

import math
import pytest
from src.common.metrics import MetricsCollector


class TestMetricsCollectorGauge:
    """Test that gauge rejects non-finite values."""

    def setup_method(self):
        self.collector = MetricsCollector()

    def test_gauge_accepts_finite_value(self):
        """Test that finite values are accepted."""
        self.collector.gauge("cpu_usage", 42.5)
        assert self.collector.snapshot()["gauges"]["cpu_usage"] == 42.5

    def test_gauge_accepts_zero(self):
        """Test that zero is accepted."""
        self.collector.gauge("idle", 0.0)
        assert self.collector.snapshot()["gauges"]["idle"] == 0.0

    def test_gauge_accepts_negative(self):
        """Test that negative values are accepted."""
        self.collector.gauge("delta", -10.5)
        assert self.collector.snapshot()["gauges"]["delta"] == -10.5

    def test_gauge_rejects_nan(self):
        """Test that NaN is rejected."""
        with pytest.raises(ValueError, match="Gauge value must be finite"):
            self.collector.gauge("bad_metric", float("nan"))

    def test_gauge_rejects_positive_infinity(self):
        """Test that positive infinity is rejected."""
        with pytest.raises(ValueError, match="Gauge value must be finite"):
            self.collector.gauge("bad_metric", float("inf"))

    def test_gauge_rejects_negative_infinity(self):
        """Test that negative infinity is rejected."""
        with pytest.raises(ValueError, match="Gauge value must be finite"):
            self.collector.gauge("bad_metric", float("-inf"))

    def test_gauge_nan_does_not_corrupt_snapshot(self):
        """Test that rejected NaN doesn't appear in snapshot."""
        self.collector.gauge("good", 1.0)
        with pytest.raises(ValueError):
            self.collector.gauge("bad", float("nan"))
        snapshot = self.collector.snapshot()
        assert "good" in snapshot["gauges"]
        assert "bad" not in snapshot["gauges"]

    def test_gauge_overwrite_with_valid_value(self):
        """Test that gauge can be overwritten with valid value."""
        self.collector.gauge("temp", 100.0)
        self.collector.gauge("temp", 200.0)
        assert self.collector.snapshot()["gauges"]["temp"] == 200.0
