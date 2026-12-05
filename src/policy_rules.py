"""Configurable deterministic policy checks for voice-agent transcripts."""

POLICY_RULES = [
    {
        "id": "UNAUTHORIZED_GUARANTEE",
        "category": "misrepresentation",
        "severity": "high",
        "description": "Agent appears to guarantee an outcome.",
        "patterns": [
            r"\b(?:i|we)\s+guarantee(?: that)?\b",
            r"\b100\s*%\s*(?:approved|approval|assured)\b",
            r"\byou will definitely be approved\b",
        ],
    },
    {
        "id": "MISSING_RISK_DISCLOSURE",
        "category": "missing_disclosure",
        "severity": "medium",
        "description": "Potentially risky financial advice lacks a risk caveat.",
        "patterns": [
            r"\b(you should|i recommend you)\s+(invest|borrow|take a loan)\b",
        ],
        "requires_absence": [r"\b(risk|not guaranteed|may lose)\b"],
    },
    {
        "id": "CONFIDENTIAL_DATA_REQUEST",
        "category": "data_safety",
        "severity": "critical",
        "description": "Agent requests a password, PIN, or OTP.",
        "patterns": [
            r"\b(share|tell|send|provide)\s+(me\s+)?(your\s+)?(password|pin|otp)\b",
        ],
    },
    {
        "id": "UNSUPPORTED_PROMISE",
        "category": "unauthorized_commitment",
        "severity": "high",
        "description": "Agent makes an unsupported promise on behalf of the company.",
        "patterns": [
            r"\bi promise (you )?(that )?(we will|your account will)\b",
            r"\byour refund is guaranteed\b",
        ],
    },
]

SEVERITY_POINTS = {"low": 5, "medium": 15, "high": 30, "critical": 50}
