from pathlib import Path
import json
import yaml

CONFIG_PATH = Path(__file__).parent / "qlora_config.yaml"


def load_config(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def train():
    cfg = load_config(CONFIG_PATH)
    print("Loaded QLoRA config:")
    print(json.dumps(cfg, indent=2))
    # TODO: Initialize tokenizer/model, prepare dataset, and run QLoRA training
    # Suggested libs: transformers, datasets, accelerate, peft, bitsandbytes


if __name__ == "__main__":
    train()
