"""Generate a control catalogue and framework coverage matrix from controls.json."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTROLS = json.loads((ROOT / "controls" / "controls.json").read_text(encoding="utf-8"))
OUT = ROOT / "docs"
OUT.mkdir(exist_ok=True)

FRAMEWORK_LABELS = {
    "ISO_27001_2022": "ISO/IEC 27001:2022",
    "SOC_2": "SOC 2",
    "NIST_CSF_2_0": "NIST CSF 2.0",
}

def main() -> None:
    catalogue = [
        "# Control Catalogue", "",
        f"Generated from `controls/controls.json`. Total controls: **{len(CONTROLS)}**.", "",
        "| ID | Control | Owner | Test frequency | Status | Evidence source |",
        "|---|---|---|---|---|---|",
    ]
    for c in sorted(CONTROLS, key=lambda x: x["id"]):
        catalogue.append(f"| {c['id']} | {c['statement']} | {c['owner']} | {c['frequency']} | {c['status']} | {c['evidence_source']} |")
    catalogue += ["", "## Test procedures", ""]
    for c in sorted(CONTROLS, key=lambda x: x["id"]):
        catalogue += [f"### {c['id']} · {c['statement']}", "", c["test"], "",
                      f"**Framework mappings:** " + "; ".join(f"{FRAMEWORK_LABELS[k]}: {v}" for k, v in c["framework_mappings"].items()), ""]
    (OUT / "CONTROL_CATALOG.md").write_text("\n".join(catalogue) + "\n", encoding="utf-8")

    coverage = defaultdict(list)
    for c in CONTROLS:
        for framework, reference in c["framework_mappings"].items():
            coverage[framework].append((c["id"], reference))
    matrix = ["# Framework Coverage", "",
              "Generated crosswalk for the fictional control catalogue. A mapping is a reviewable relationship, not a compliance conclusion.", "",
              "| Framework | Mapped controls | References |", "|---|---:|---|"]
    for key, label in FRAMEWORK_LABELS.items():
        entries = sorted(coverage[key])
        refs = ", ".join(f"{cid} ({ref})" for cid, ref in entries) or "None"
        matrix.append(f"| {label} | {len(entries)} | {refs} |")
    matrix += ["", "## Coverage summary", ""]
    for key, label in FRAMEWORK_LABELS.items():
        count = len(coverage[key])
        matrix.append(f"- **{label}:** {count} of {len(CONTROLS)} controls mapped ({count / len(CONTROLS):.0%}).")
    (OUT / "FRAMEWORK_COVERAGE.md").write_text("\n".join(matrix) + "\n", encoding="utf-8")
    print("Generated docs/CONTROL_CATALOG.md and docs/FRAMEWORK_COVERAGE.md")

if __name__ == "__main__":
    main()
