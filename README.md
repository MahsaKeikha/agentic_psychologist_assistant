# Agentic Psychologist Practice Assistant

Multi agent **practice workflow helper** for organizing session prep materials: intake structure, session agenda template, psychoeducation resource list, homework ideas for clinician review, risk screening prompts for professionals, referral notes, and a human gate.

## Critical limits

- This is **not a psychologist**, **not therapy**, and **not a diagnostic tool**.
- It does **not** replace licensed clinical care.
- It must **not** be used to diagnose, prescribe, or treat mental health conditions.
- In a crisis, contact local emergency services or the 988 Suicide and Crisis Lifeline (US).
- All outputs require review by a qualified human professional before any client use.

## Quick start

```bash
cd agentic_psychologist_assistant
python3 run_session.py --session SES-5001 --offline
```

## Agents

| Agent | Role |
|-------|------|
| Intake structure | Organize facts already written in the session file |
| Session plan | Agenda template for clinician |
| Psychoeducation | Public education topics list (not treatment) |
| Skills ideas | Optional practice ideas for clinician to adapt |
| Risk prompts | Professional screening question reminders only |
| Referral | When to consider specialist referral (process notes) |
| Notes template | Structured note headings for the clinician |
| Gatekeeper | Human clinician review pack |

## Human gate

Nothing is approved for client delivery unless a licensed clinician passes `--ship` after review.
