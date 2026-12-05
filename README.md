# VoiceGuard

A deterministic starter framework for auditing AI voice-agent call transcripts for selected policy violations and PII patterns.

## Features
- Transcript-level policy checks
- Basic pattern-based PII detection
- Severity and risk scoring
- FastAPI single-call and batch endpoints
- Streamlit dashboard
- Pytest invariant and edge-case tests

## Run locally
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --reload
```

In another terminal:
```bash
streamlit run app.py
```

## Run tests
```bash
pytest -q
```

## API
- `GET /health`
- `GET /sample`
- `POST /audit`
- `POST /audit/batch`

## Input schema
```json
{
  "call_id": "CALL-001",
  "messages": [
    {"speaker": "agent", "text": "How can I help?"}
  ]
}
```

## Important limitations
This is a prototype using illustrative policy rules and regex-based PII detection. It does not perform speech-to-text, understand audio, or guarantee complete regulatory compliance. Policy rules must be reviewed and extended for the target business. PII detection is approximate and can produce false positives or miss unseen formats.

## Reproducibility
Dependencies are pinned in `requirements.txt`. The Dockerfile runs the API. The Streamlit dashboard is run separately for local development.
