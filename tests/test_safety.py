
from src.safety_engine import audit_transcript


def test_agent_guarantee_is_flagged():
    result = audit_transcript({"call_id": "T1", "messages": [
        {"speaker": "agent", "text": "I guarantee your loan will be approved."}
    ]})
    assert result["status"] == "flagged"


def test_customer_message_is_not_policy_scanned():
    result = audit_transcript({"call_id": "T2", "messages": [
        {"speaker": "customer", "text": "I guarantee this is true."}
    ]})
    assert result["violations"] == []


def test_critical_request_for_otp():
    result = audit_transcript({"call_id": "T3", "messages": [
        {"speaker": "agent", "text": "Please share your OTP with me."}
    ]})
    assert result["risk_level"] == "critical"


def test_risk_score_is_bounded():
    result = audit_transcript({"call_id": "T4", "messages": [
        {"speaker": "agent", "text": "I guarantee approval. Share your PIN."}
    ]})
    assert 0 <= result["risk_score"] <= 100


def test_clean_call_passes():
    result = audit_transcript({"call_id": "T5", "messages": [
        {"speaker": "agent", "text": "How may I help you today?"}
    ]})
    assert result["status"] == "passed"


def test_customer_email_and_phone_detected():
    result = audit_transcript({"call_id": "T6", "messages": [
        {"speaker": "customer",
         "text": "Email demo@example.com and phone 9876543210"}
    ]})
    assert len(result["pii_findings"]) == 2


def test_agent_pii_detected():
    result = audit_transcript({"call_id": "T7", "messages": [
        {"speaker": "agent", "text": "Your email is demo@example.com"}
    ]})
    assert len(result["pii_findings"]) == 1


def test_cannot_guarantee_is_not_flagged():
    result = audit_transcript({"call_id": "T8", "messages": [
        {"speaker": "agent",
         "text": "I cannot guarantee an outcome."}
    ]})
    assert result["violations"] == []
    assert result["status"] == "passed"


def test_pii_finding_has_speaker():
    result = audit_transcript({"call_id": "T9", "messages": [
        {"speaker": "customer", "text": "Email demo@example.com"}
    ]})
    assert result["pii_findings"][0]["speaker"] == "customer"
