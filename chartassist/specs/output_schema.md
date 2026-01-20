# Output Schema

Expected JSON structure for model outputs:

- patient_id: string
- triage_level: one of [low, medium, high]
- critical_flags: array of strings (e.g., ["sepsis", "hypoxia"]) 
- summary_sections:
  - history: string
  - assessment: string
  - plan: string
- citations: array of objects with { section, span, source }
