"""Apply the strengthened three-vertex-cover criterion."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "threecover"))
from recognize import classify as first  # noqa: E402

PROVED = {"1234", "1255", "1256", "1356"}


def classify(n, edges):
    report = first(n, edges)
    report["tests"] = sorted(set(report["tests"]) - PROVED)
    if report["status"] == "conditional" and not report["tests"]:
        report["status"] = "proved"
    return report


if __name__ == "__main__":
    data = json.load(sys.stdin)
    print(json.dumps(classify(data["n"], data["arcs"])))
