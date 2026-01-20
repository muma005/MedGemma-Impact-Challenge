from typing import List, Dict

REQUIRED_SECTIONS = {"history", "assessment", "plan"}


def coverage_score(outputs: List[Dict]) -> float:
    if not outputs:
        return 0.0
    covered = 0
    for o in outputs:
        secs = set((o.get("summary_sections") or {}).keys())
        if REQUIRED_SECTIONS.issubset(secs):
            covered += 1
    return covered / len(outputs)
