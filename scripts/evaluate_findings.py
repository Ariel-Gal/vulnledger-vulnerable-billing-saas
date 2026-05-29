"""Minimal helper for mapping scanner findings to benchmark ground truth.

Input format is intentionally simple JSON:
[
  {"file": "backend/app/routes/reports.py", "category": "SQL Injection", "line": 12, "message": "..."}
]
"""

import json
import sys
from pathlib import Path

import yaml


def load_cases() -> list[dict]:
    data = yaml.safe_load(Path("ground-truth.yml").read_text(encoding="utf-8"))
    return data["cases"]


def rough_match(finding: dict, case: dict) -> bool:
    if finding.get("file") != case.get("file"):
        return False
    cat = (finding.get("category") or finding.get("rule") or "").lower()
    expected = (case.get("category") or "").lower()
    return any(part in cat for part in expected.split()) or any(part in expected for part in cat.split())


def main(path: str) -> None:
    findings = json.loads(Path(path).read_text(encoding="utf-8"))
    cases = load_cases()
    matched = set()
    for finding in findings:
        for case in cases:
            if rough_match(finding, case):
                matched.add(case["id"])
                break
    real_cases = [c for c in cases if c["class"] in {"TP", "FN"}]
    safe_cases = [c for c in cases if c["class"] in {"FP", "TN"}]
    print(json.dumps({
        "matched_cases": sorted(matched),
        "real_cases": len(real_cases),
        "safe_cases": len(safe_cases),
        "matched_real": len([c for c in real_cases if c["id"] in matched]),
        "matched_safe": len([c for c in safe_cases if c["id"] in matched]),
    }, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python scripts/evaluate_findings.py findings.json")
    main(sys.argv[1])
