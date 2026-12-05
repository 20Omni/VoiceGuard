# Problem 4 – AI Voice Agent Safety & Invariant Verification

Candidate Name: Omni Sharma

Institution & Roll Identifier: VIT Bhopal University | 23BAI10207

GitHub Repository Link: https://github.com/20Omni/VoiceGuard

Target Commit Hash: To be provided with final coordinator submission

1. Problem Definition
VoiceGuard is a prototype framework for auditing AI voice-agent conversation transcripts against selected safety policies and potential personally identifiable information (PII) exposure. It accepts text transcripts and identifies selected unsafe agent statements and PII patterns. Audio capture and speech-to-text transcription are outside the current implementation scope.

2. Solution Approach with Use Case
A reviewer uploads a JSON file containing one or more call transcripts through the Streamlit interface. VoiceGuard scans all speakers' messages for selected PII patterns and applies policy rules only to agent messages. It assigns severity, calculates a risk score, and displays a per-call report with evidence and message indices. Reviewers can inspect and download JSON audit reports.

The deterministic rule-based approach was selected for explainability, repeatability, and low processing overhead. It is less capable of interpreting context than a trained language model, so its policy rules are deliberately limited and configurable.
3. User Interface Design
The Streamlit dashboard accepts JSON transcript uploads and displays the number of calls audited, flagged calls, total findings, per-call risk levels, policy violations, and PII findings. Individual JSON reports can be downloaded for review.
4. System Architecture & Technical Approach
The application uses Python, FastAPI, and Streamlit. FastAPI provides health, sample-data, single-call audit, and batch-audit endpoints. The safety engine applies regular-expression policy rules to agent messages. A separate PII detector scans messages for email, phone, Aadhaar-like, and payment-card-like patterns. The risk scorer assigns severity points, adds a bounded contribution for PII findings, and caps the final score at 100. Pytest is used for automated tests. The prototype does not currently use persistent database storage, live audio ingestion, or speech recognition.
5. Invariants, Concurrency & Edge Conditions
The implementation keeps the risk score within [0,100], applies policy checks only to agent messages, scans PII across speakers, and attaches message indices to findings. Nine automated tests passed, covering guarantee detection, customer-message policy exclusion, OTP requests, score bounds, clean calls, customer and agent PII detection, negated guarantee handling, and speaker attribution. The batch endpoint currently processes calls synchronously; concurrent request load and queue-based processing have not yet been benchmarked.
6. Empirical Benchmarks & Performance Metrics
A local in-process benchmark audited 100,000 generated sample transcripts on Python 3.10.11 and Windows 10. Measured results were:
- Total execution time: 3.29 seconds
- Throughput: 30,440.23 calls/second
- Average latency: 0.0313 ms
- P50 latency: 0.0270 ms
- P95 latency: 0.0631 ms
- P99 latency: 0.1030 ms
These figures measure sequential calls to the audit function in the local benchmark. They do not represent end-to-end API latency, concurrent throughput, audio processing, or production performance. CPU, RAM, and exact transcript-size measurements were not recorded.
7. Trade-Off Analysis & Scalability Limits
Regular expressions provide deterministic, explainable, and fast checks, but can miss unseen formats and produce context-related false positives. The current benchmark is sequential and does not establish performance under concurrent traffic. At 10× workload, the next architectural steps would be a bounded message queue, multiple stateless audit workers, persistent result storage, backpressure, and monitoring of latency and queue depth. Policy rules and PII patterns require domain-specific review before production use.
8. AI Assistance Audit Log
ChatGPT was used as a development assistant for project planning, code drafting, debugging guidance, test-case suggestions, and documentation. During testing, an initially broad guarantee-detection expression also matched the safe statement “I cannot guarantee an outcome.” The false positive was identified using the sample transcript, and the rule was narrowed to detect explicit “I guarantee” or “we guarantee” phrasing. The application was restarted and the sample was re-audited to verify the correction. The developer ran the tests and benchmark locally and reviewed the resulting outputs.