"""Lightweight PII detection. This is pattern-based, not a complete DLP system."""
import re

PATTERNS = {
    "email": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
    "phone": re.compile(r"(?<!\d)(?:\+?\d{1,3}[- ]?)?[6-9]\d{9}(?!\d)"),
    "aadhaar_like": re.compile(r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)"),
    "payment_card_like": re.compile(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)"),
}

def detect_pii(text: str) -> list[dict]:
    findings = []
    for kind, pattern in PATTERNS.items():
        for match in pattern.finditer(text or ""):
            findings.append({
                "type": kind,
                "value": match.group(0),
                "start": match.start(),
                "end": match.end(),
            })
    return findings
