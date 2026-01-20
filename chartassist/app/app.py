import argparse
import json
from pathlib import Path
from .inference import generate_summary

SAMPLES_IN = Path(__file__).parents[1] / "data" / "samples" / "example_inputs.json"


def run(inputs_path: Path):
    with inputs_path.open("r", encoding="utf-8") as f:
        items = json.load(f)
    outputs = []
    for item in items:
        res = generate_summary(item["note_text"])  # type: ignore
        outputs.append({"patient_id": item["patient_id"], **res})
    print(json.dumps(outputs, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ChartAssist CLI")
    parser.add_argument("--inputs", type=str, default=str(SAMPLES_IN), help="Path to input JSON file")
    args = parser.parse_args()
    run(Path(args.inputs))
