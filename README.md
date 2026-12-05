# VoiceGuard

A deterministic starter framework for auditing AI voice-agent call transcripts for selected policy violations and PII patterns.

## Features
- Transcript-level policy checks
- Basic pattern-based PII detection
- Severity and risk scoring
- FastAPI single-call and batch endpoints
- Streamlit dashboard
- Pytest invariant and edge-case tests

## One-Command Execution (Windows)

Run the complete VoiceGuard evaluation workflow using PowerShell:

```powershell
.\run.ps1
```

The script:
1. Runs the automated invariant and edge-case test suite.
2. Evaluates the sample call dataset.
3. Generates a JSON audit report at `reports/sample_audit.json`.
4. Runs a 10,000-call performance benchmark.
5. Starts the FastAPI service at `http://127.0.0.1:8001`.

The evaluation steps completed in approximately 2.44 seconds in the tested Windows environment, excluding API startup and dependency installation.

**Prerequisites:** Python 3.10.11, dependencies installed from `requirements.txt`, and the project virtual environment activated.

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
