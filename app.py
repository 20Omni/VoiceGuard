import json
import pandas as pd
import streamlit as st
from src.safety_engine import audit_transcript

st.set_page_config(page_title="VoiceGuard", page_icon="🛡️", layout="wide")
st.title("🛡️ VoiceGuard")
st.caption("Deterministic safety and policy auditing for AI voice-agent transcripts")

uploaded = st.file_uploader("Upload a JSON file containing one call or a list of calls", type=["json"])
if uploaded:
    try:
        payload = json.load(uploaded)
        calls = payload if isinstance(payload, list) else [payload]
        reports = [audit_transcript(call) for call in calls]
        df = pd.DataFrame([{
            "Call ID": r["call_id"], "Status": r["status"],
            "Risk": r["risk_level"], "Score": r["risk_score"],
            "Violations": len(r["violations"]), "PII findings": len(r["pii_findings"])
        } for r in reports])
        a, b, c = st.columns(3)
        a.metric("Calls audited", len(reports))
        b.metric("Flagged calls", sum(r["status"] == "flagged" for r in reports))
        c.metric("Total findings", sum(len(r["violations"]) + len(r["pii_findings"]) for r in reports))
        st.subheader("Audit overview")
        st.dataframe(df, use_container_width=True)
        for report in reports:
            with st.expander(f'{report["call_id"]} — {report["risk_level"].upper()} ({report["risk_score"]}/100)'):
                st.write("Policy violations")
                st.json(report["violations"])
                st.write("PII findings")
                st.json(report["pii_findings"])
                st.download_button(
                    "Download report",
                    data=json.dumps(report, indent=2),
                    file_name=f'{report["call_id"]}_audit.json',
                    mime="application/json",
                    key=f'download_{report["call_id"]}'
                )
    except Exception as exc:
        st.error(f"Could not process file: {exc}")
else:
    st.info("Upload data/sample_calls.json to run your first audit.")
