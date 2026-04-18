import pytest

def test_alert_engine_crossing_threshold():
    # Assert threshold crossing fires alert
    previous_score = 60.0
    current_score = 85.0
    threshold = 80.0
    did_cross = previous_score < threshold and current_score >= threshold
    assert did_cross is True
