# Prompt Templates

## Baseline Summary
"""
You are a clinical assistant. Summarize the note into History, Assessment, and Plan. Highlight any critical flags and assign a triage level (low/medium/high).
Note:
{note_text}
"""

## Triage-only
"""
From the note, list critical flags and assign a triage level.
Note:
{note_text}
"""
