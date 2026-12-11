"""Optional AI-assisted test/evidence suggestions. Output is advisory and requires human review.

Environment:
  OPENAI_API_KEY: API key for an OpenAI-compatible chat completions endpoint
  OPENAI_BASE_URL: optional base URL, defaults to https://api.openai.com/v1
  OPENAI_MODEL: optional model name, defaults to gpt-4o-mini

Example:
  python scripts/ai_assist.py IAM-02
"""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTROLS = json.loads((ROOT / "controls" / "controls.json").read_text(encoding="utf-8"))

def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/ai_assist.py CONTROL-ID")
        return 2
    control = next((c for c in CONTROLS if c["id"] == sys.argv[1].upper()), None)
    if not control:
        print(f"Unknown control: {sys.argv[1]}")
        return 2
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Set OPENAI_API_KEY to use AI-assisted suggestions. No data was sent.")
        return 2

    base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    prompt = {
        "task": "Suggest an auditable test plan and evidence checklist for this control.",
        "control": control,
        "constraints": [
            "Treat this as a fictional example.",
            "Do not claim the control is effective or compliant.",
            "Separate objective evidence from interview statements.",
            "Include sample-based test steps, expected results, and limitations.",
            "Return concise JSON with keys: test_steps, evidence_checklist, likely_gaps, human_review_questions.",
            "All recommendations require review by a qualified control owner or auditor."
        ]
    }
    body = json.dumps({
        "model": model,
        "temperature": 0.2,
        "messages": [
            {"role": "system", "content": "You are an audit-support assistant. You provide advisory suggestions only and never make compliance determinations."},
            {"role": "user", "content": json.dumps(prompt)}
        ]
    }).encode("utf-8")
    request = urllib.request.Request(
        f"{base_url}/chat/completions", data=body,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            result = json.loads(response.read().decode("utf-8"))
        print(result["choices"][0]["message"]["content"])
        print("\nREMINDER: AI output is advisory. Validate sources, evidence sufficiency, and conclusions with a human reviewer.")
        return 0
    except (urllib.error.URLError, KeyError, ValueError, TimeoutError) as exc:
        print(f"AI request failed: {exc}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
