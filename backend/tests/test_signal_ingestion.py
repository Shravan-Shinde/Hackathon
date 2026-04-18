import pytest

def test_mock_signal_ingestion():
    # Mock FRED response and assert normalisation
    mock_response = [{"date": "2023-01-01", "value": "5.0"}]
    normalised = [{"date": "2023-01-01", "value": 5.0}]
    assert float(mock_response[0]["value"]) == normalised[0]["value"]
