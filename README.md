# Human-in-the-Loop Intake Triage (AI + Ops Pattern)

A lightweight reference implementation of a **human-in-the-loop** intake workflow that mirrors how modern teams deploy AI responsibly: automation assists, but **a human approves** before action.

## Why this exists
Organizations want AI speed without losing control. This project demonstrates:
- Clear decision rules + explainability
- Risk scoring (stubbed “AI” scoring pattern)
- Human approval gates
- Audit-friendly logging output

## What it does
1. Reads intake requests from `sample_requests.json`
2. Computes a triage decision:
   - `AUTO_APPROVE` (low risk)
   - `NEEDS_REVIEW` (medium risk)
   - `REJECT` (high risk)
3. Requires a human confirmation for anything that is not auto-approved

## How to run
```bash
pip install -r requirements.txt
python triage.py
```

## Output
The script prints a summary decision per request, including:
- risk score
- reasons
- recommended action
- human decision (when required)

## Notes
- The “AI” scoring is intentionally stubbed so this repo can run anywhere.
- Replace `ai_score_stub()` with a real model/API when needed.

## Author
Halima Muhammad
