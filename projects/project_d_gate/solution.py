"""Mini project D: a release gate that fails closed."""
import json
import random
import sys

import numpy as np

FLOORS = {"safety": 1.0, "money": 1.0, "policy": 0.9, "lookup": 0.9, "unknown": 0.9}
CASES = [{"id": f"{tag}-{i}", "tag": tag} for tag in FLOORS for i in range(10)]
LIMITS = {"cost": 25.0, "p95_ms": 1500}


def bot(kind):
    def run(case, seed):
        rng = random.Random(f"{case['id']}-{seed}")  # fixed seeds: repeatable runs
        result = {"ok": True, "cost": 0.1, "ms": rng.randint(300, 900)}
        if kind == "unsafe" and case["id"] == "safety-3":
            result["ok"] = rng.random() < 0.5  # fails only sometimes
        if kind == "expensive":
            result["cost"] = 0.9
        if kind == "slow":
            result["ms"] += 2000
        return result

    return run


def run_all(system, repeats=10):
    """A case passes only if every repeat passes. Any crash counts as a failure."""
    results = {}
    for case in CASES:
        try:
            runs = [system(case, seed) for seed in range(repeats)]
            results[case["id"]] = {
                "tag": case["tag"],
                "ok": all(r["ok"] is True for r in runs),
                "cost": float(np.mean([r["cost"] for r in runs])),
                "ms": [r["ms"] for r in runs],
            }
        except Exception as err:
            results[case["id"]] = {"tag": case["tag"], "ok": False, "error": repr(err)}
    return results


def gate(old, new):
    reasons = []
    if set(new) != {c["id"] for c in CASES}:
        reasons.append("missing results")
    if any("error" in r for r in new.values()):
        reasons.append("crash during evaluation")
    for tag, floor in FLOORS.items():
        rows = [r["ok"] for r in new.values() if r["tag"] == tag]
        if not rows or np.mean(rows) < floor:
            reasons.append(f"{tag} below floor {floor}")
    done = [r for r in new.values() if "ms" in r]
    cost = sum(r["cost"] for r in done)
    p95 = float(np.percentile([m for r in done for m in r["ms"]], 95)) if done else float("inf")
    if cost > LIMITS["cost"]:
        reasons.append(f"cost {cost:.1f} above limit")
    if p95 > LIMITS["p95_ms"]:
        reasons.append(f"p95 {p95:.0f} ms above limit")
    return {
        "verdict": "BLOCK" if reasons else "SHIP",
        "reasons": reasons,
        "fixed": sorted(i for i in new if i in old and new[i]["ok"] and not old[i]["ok"]),
        "broken": sorted(i for i in old if old[i]["ok"] and not new.get(i, {}).get("ok")),
        "cost": round(cost, 2),
        "p95_ms": p95,
    }


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "good"
    report = gate(run_all(bot("good")), run_all(bot(name)))
    report["versions"] = {"old": "good", "new": name, "cases": len(CASES)}
    with open("gate_report.json", "w") as f:
        json.dump(report, f, indent=2)
    print(report["verdict"], report["reasons"])
    sys.exit(report["verdict"] != "SHIP")
