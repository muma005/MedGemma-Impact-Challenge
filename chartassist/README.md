# ChartAssist

A structured workspace for clinical note triage and summarization using prompt baselines and QLoRA fine-tuning.

## Structure
- data/: raw MIMIC notes, cleaned JSONL, and sample IO
- specs/: output schema, critical definitions, prompt templates
- notebooks/: data exploration, prompt baseline, QLoRA finetune, evaluation
- training/: finetune script and QLoRA config
- models/: base model, LoRA adapters, GGUF exports
- app/: simple CLI + inference utilities
- evaluation/: coverage + triage checks, failure cases
- diagrams/: system flow documentation

## Quickstart
1. Create a Python venv and install deps
2. Explore data in notebooks
3. Run finetune (optional)
4. Test inference via app CLI

## Notes
- Place raw MIMIC CSVs under data/raw/
- Keep PHI out of samples; use de-identified data only.
