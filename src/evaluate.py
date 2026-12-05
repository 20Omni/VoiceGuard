import json
from pathlib import Path
from src.safety_engine import audit_transcript
from src.report_generator import save_report

def main():
    root = Path(__file__).resolve().parent.parent
    input_file = root / "data" / "sample_calls.json"
    output_file = root / "reports" / "sample_audit.json"

    calls = json.loads(input_file.read_text(encoding="utf-8"))
    results = [audit_transcript(call) for call in calls]

    report = {
        "total_calls": len(results),
        "flagged_calls": sum(r["status"] == "flagged" for r in results),
        "passed_calls": sum(r["status"] == "passed" for r in results),
        "total_violations": sum(len(r["violations"]) for r in results),
        "total_pii_findings": sum(len(r["pii_findings"]) for r in results),
        "all_invariants_passed": all(
            all(r["invariants"].values()) for r in results
        ),
        "results": results
    }

    save_report(report, str(output_file))

    print("\n===== VOICEGUARD SAMPLE EVALUATION =====")
    print(f"Total calls: {report['total_calls']}")
    print(f"Flagged calls: {report['flagged_calls']}")
    print(f"Passed calls: {report['passed_calls']}")
    print(f"Policy violations: {report['total_violations']}")
    print(f"PII findings: {report['total_pii_findings']}")
    print(f"All invariants passed: {report['all_invariants_passed']}")
    print(f"Report saved: {output_file}")

    if not report["all_invariants_passed"]:
        raise SystemExit("Invariant verification failed")

if __name__ == "__main__":
    main()
