
from pathlib import Path
import json

DATA = Path(__file__).resolve().parents[1] / "simulator" / "cloud_attack_logs.json"

def investigate(incident_name):
    events = json.loads(DATA.read_text(encoding="utf-8"))
    if incident_name == "Unusual IAM activity":
        selected = [e for e in events if e["category"] == "iam"]
    else:
        selected = [e for e in events if e["category"] == "network"]

    indicators = sorted({e["indicator"] for e in selected if e.get("indicator")})
    suspicious = [e for e in selected if e["severity"] in ("high", "critical")]
    findings = [f'{e["timestamp"]}: {e["summary"]}' for e in suspicious]
    if not findings:
        findings = ["No high-severity events found in the selected simulated dataset."]
    return {
        "risk": "HIGH" if suspicious else "LOW",
        "events_analysed": len(selected),
        "indicators": indicators,
        "findings": findings,
        "recommendations": [
            "Preserve the original logs and investigate the affected identity or instance.",
            "Validate the indicators against trusted telemetry.",
            "Escalate containment decisions to an authorized human responder.",
        ],
    }
