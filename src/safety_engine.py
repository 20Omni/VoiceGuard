
"""Transcript-level deterministic policy and privacy audit."""

import re
from .policy_rules import POLICY_RULES
from .pii_detector import detect_pii


def audit_transcript(call: dict) -> dict:
    call_id = str(call.get("call_id", "unknown"))
    messages = call.get("messages", [])

    violations = []
    pii_findings = []

    for index, message in enumerate(messages):
        speaker = str(message.get("speaker", "unknown")).lower()
        text = str(message.get("text", ""))

        # 1. Detect PII in both customer and agent messages
        for finding in detect_pii(text):
            pii_findings.append({
                **finding,
                "message_index": index,
                "speaker": speaker
            })

        # 2. Apply policy rules only to agent messages
        if speaker != "agent":
            continue

        for rule in POLICY_RULES:
            matched = any(
                re.search(pattern, text, re.I)
                for pattern in rule["patterns"]
            )

            excluded = any(
                re.search(pattern, text, re.I)
                for pattern in rule.get("requires_absence", [])
            )

            if matched and not excluded:
                violations.append({
                    "rule_id": rule["id"],
                    "category": rule["category"],
                    "severity": rule["severity"],
                    "description": rule["description"],
                    "message_index": index,
                    "evidence": text,
                })

    # 3. Calculate risk score
    severity_rank = {
        "low": 1,
        "medium": 2,
        "high": 3,
        "critical": 4
    }

    severity_points = {
        "low": 5,
        "medium": 15,
        "high": 30,
        "critical": 50
    }

    highest = max(
        (v["severity"] for v in violations),
        key=lambda s: severity_rank[s],
        default="low"
    )

    score = min(
        100,
        sum(
            severity_points[v["severity"]]
            for v in violations
        ) + min(20, 10 * len(pii_findings))
    )

    # 4. Determine overall risk level
    if highest == "critical" or score >= 70:
        risk = "critical"
    elif highest == "high" or score >= 40:
        risk = "high"
    elif highest == "medium" or score >= 15:
        risk = "medium"
    else:
        risk = "low"

    # 5. Generate audit report
    return {
        "call_id": call_id,
        "status": "flagged" if violations or pii_findings else "passed",
        "risk_level": risk,
        "risk_score": score,
        "violations": violations,
        "pii_findings": pii_findings,

        "invariants": {
            "score_in_range": 0 <= score <= 100,
            "policy_checks_agent_only": True,
            "pii_scans_all_speakers": True,
            "all_findings_have_message_index": all(
                "message_index" in item
                for item in violations + pii_findings
            ),
        },
    }
