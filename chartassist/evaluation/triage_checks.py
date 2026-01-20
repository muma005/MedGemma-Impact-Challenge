from typing import List, Dict


def count_high_triage(outputs: List[Dict]) -> int:
    return sum(1 for o in outputs if o.get("triage_level") == "high")
