"""Read-only API for the fictional control catalogue."""
import json
from pathlib import Path
from fastapi import FastAPI, HTTPException, Query

ROOT = Path(__file__).resolve().parents[1]
CONTROLS = json.loads((ROOT / "controls" / "controls.json").read_text(encoding="utf-8"))
FRAMEWORKS = {
    "ISO_27001_2022": "ISO/IEC 27001:2022",
    "SOC_2": "SOC 2",
    "NIST_CSF_2_0": "NIST CSF 2.0",
}

app = FastAPI(
    title="Multi-Framework Control Engineering API",
    version="1.0.0",
    description="Read-only API over a fictional, illustrative security control library.",
)

@app.get("/health")
def health():
    return {"status": "ok", "control_count": len(CONTROLS)}

@app.get("/controls")
def list_controls(framework: str | None = Query(default=None), owner: str | None = Query(default=None)):
    if framework and framework not in FRAMEWORKS:
        raise HTTPException(status_code=400, detail=f"Unknown framework. Choose one of: {', '.join(FRAMEWORKS)}")
    results = CONTROLS
    if framework:
        results = [c for c in results if framework in c["framework_mappings"]]
    if owner:
        results = [c for c in results if c["owner"].casefold() == owner.casefold()]
    return {"count": len(results), "controls": results}

@app.get("/controls/{control_id}")
def get_control(control_id: str):
    for control in CONTROLS:
        if control["id"] == control_id.upper():
            return control
    raise HTTPException(status_code=404, detail="Control not found")

@app.get("/frameworks/coverage")
def framework_coverage():
    coverage = {}
    for key, label in FRAMEWORKS.items():
        mapped = [
            {"control_id": c["id"], "reference": c["framework_mappings"][key]}
            for c in CONTROLS if key in c["framework_mappings"]
        ]
        coverage[key] = {"name": label, "mapped_controls": len(mapped), "total_controls": len(CONTROLS), "mappings": mapped}
    return coverage
