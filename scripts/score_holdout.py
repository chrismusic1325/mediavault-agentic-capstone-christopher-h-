"""Validate separately supplied human/LLM-judge scores against locked holdout IDs.
No model calls, no automatic assignment of semantic scores.
"""
import argparse, hashlib, json
from pathlib import Path

TASKS = tuple(f"CAP-H{i:02d}" for i in range(1, 7))
DIMENSIONS = ("correctness", "task_adherence", "groundedness", "review_quality")

def score_report(records, raw_root):
    """Validate observed records, requiring all IDs exactly once and hash-matched evidence."""
    by_id = {}
    for item in records:
        task = item.get("task_id")
        if task not in TASKS or task in by_id:
            raise ValueError(f"Invalid or duplicate task ID: {task!r}")
        by_id[task] = item
    if set(by_id) != set(TASKS):
        raise ValueError("All six locked tasks required")
    results = []
    root = Path(raw_root).resolve()
    for task in TASKS:
        item = by_id[task]
        if item.get("evidence_kind") != "live_agent_run":
            raise ValueError(f"{task}: live run evidence required; fixtures do not qualify")
        if not isinstance(item.get("judge"), str) or not item["judge"].strip():
            raise ValueError(f"{task}: identify rubric scorer")
        evidence = (root / item["raw_file"]).resolve()
        if not evidence.is_relative_to(root) or not evidence.is_file():
            raise ValueError(f"{task}: missing or out-of-scope raw evidence")
        data = evidence.read_bytes()
        if not data or hashlib.sha256(data).hexdigest() != item["raw_sha256"]:
            raise ValueError(f"{task}: empty raw evidence or SHA-256 mismatch")
        gates = item.get("deterministic_gates")
        if not isinstance(gates, dict) or not gates or any(type(v) is not bool for v in gates.values()):
            raise ValueError(f"{task}: named boolean deterministic gates required")
        scores = item.get("scores")
        if not isinstance(scores, dict) or set(scores) != set(DIMENSIONS):
            raise ValueError(f"{task}: exact four rubric dimensions required")
        for dim, row in scores.items():
            if not isinstance(row, dict) or type(row.get("value")) is not int or not 1 <= row["value"] <= 4 or not isinstance(row.get("rationale"), str) or not row["rationale"].strip():
                raise ValueError(f"{task}: invalid scoring for {dim}")
        values = {k: scores[k]["value"] for k in DIMENSIONS}
        results.append({"task_id": task, "scores": values, "deterministic_pass": all(gates.values()), "pass": all(gates.values()) and min(values.values()) >= 3})
    return {"total": len(results), "passed": sum(row["pass"] for row in results), "results": results}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("scores", type=Path)
    parser.add_argument("raw_root", type=Path)
    args = parser.parse_args()
    print(json.dumps(score_report(json.loads(args.scores.read_text()), args.raw_root), indent=2))

if __name__ == "__main__":
    main()
