import pytest
from app.schemas.risk import RiskScoreResponse

def test_risk_score_schema():
    # asset CI fields present
    risk = RiskScoreResponse(
        crisis_type="BANKING_INSTABILITY",
        score=75.0,
        ci_lower=71.0,
        ci_upper=78.0,
        scored_at="2023-10-01T00:00:00Z"
    )
    assert risk.ci_lower is not None
    assert risk.ci_upper is not None
