# F19 | Agentic Psychologist Practice Assistant

A reference implementation of a governed multi-agent system for clinician-supervised psychology practice workflows. The repository demonstrates how specialized agents can collaborate across session intake organization, session planning, psychoeducation preparation, skills ideas, professional risk-screening prompts, referral considerations, clinical note structure, and a final licensed-clinician review gate.

This repository is part of the Agentic AI Library and is intended for education, workflow engineering, architecture study, clinical-operations prototyping, and adaptation into systems used under qualified professional supervision.

## Critical scope limits

This system is not a psychologist, is not therapy, and is not a diagnostic or treatment system. It does not replace licensed clinical care and should not be used to diagnose, prescribe, independently select treatment, or make emergency mental-health decisions.

The architecture is designed for practice organization and preparation. All client-facing or clinically consequential output requires review by a qualified professional operating under the applicable professional, legal, privacy, and institutional requirements.

## What this system does

The workflow starts from a session file and turns it into a structured clinician-review package. It separates factual intake, session planning, educational resources, optional skill ideas, risk-screening reminders, referral considerations, and documentation support so those functions remain independently reviewable.

A typical run can:

- organize facts already present in the session record
- prepare a session agenda template
- identify relevant psychoeducation topics for clinician review
- suggest optional skills or practice ideas for a clinician to adapt
- surface professional risk-screening prompts and areas requiring attention
- prepare referral-process notes when specialist involvement may be appropriate
- create structured clinical-note headings
- consolidate the material into a practice pack
- stop before any client delivery until a licensed clinician explicitly approves it

## Multi-agent architecture

| Agent | Responsibility | Typical output |
|---|---|---|
| Intake Agent | Organize client or session facts already present in the source file | intake note |
| Session Agent | Prepare a clinician-facing agenda and session structure | session plan |
| Psychoeducation Agent | Identify public educational topics relevant to the stated session context | psychoeducation resource |
| Skills Agent | Suggest optional practice ideas for professional adaptation | skills note |
| Risk Agent | Surface professional screening prompts and risk-review reminders | risk-prompt note |
| Referral Agent | Identify process considerations for specialist or higher-level referral | referral note |
| Notes Agent | Prepare structured headings for clinician documentation | notes template |
| Gatekeeper Agent | Consolidate artifacts and enforce licensed-clinician review | practice pack |

The design keeps supportive preparation distinct from diagnosis and treatment authority.

## End-to-end workflow

A typical session workflow proceeds as follows:

1. Intake Agent organizes the existing session facts.
2. Session Agent prepares the proposed agenda.
3. Psychoeducation Agent identifies educational material for clinician review.
4. Skills Agent proposes optional practice ideas.
5. Risk Agent surfaces areas that may require professional screening or escalation.
6. Referral Agent prepares process-level referral considerations.
7. Notes Agent creates a structured documentation template.
8. Gatekeeper Agent consolidates the package.
9. The workflow stops at the clinician gate unless `--ship` is explicitly provided.

If information is incomplete, risk concerns are unresolved, or the case exceeds the intended workflow scope, the correct result is hold or professional escalation rather than automatic completion.

## Repository structure

```text
agentic_psychologist_assistant/
  README.md
  config.py
  memory.py
  llm_client.py
  orchestrator.py
  run_session.py
  agents/
    intake_agent.py
    session_agent.py
    psychoeducation_agent.py
    skills_agent.py
    risk_agent.py
    referral_agent.py
    notes_agent.py
    gatekeeper_agent.py
  tools/
  checklists/
    clinician_gate.md
  examples/
    sample_practice/
      sessions/
      notes/
      resources/
      drafts/
      exports/
```

## Quick start

Run the sample session in offline mode:

```bash
python3 run_session.py --session SES-5001 --offline
```

Where a live model client is configured:

```bash
export ANTHROPIC_API_KEY=your_key_here
python3 run_session.py --session SES-5001 --live
```

Offline mode is useful for studying orchestration, artifact flow, and governance boundaries without an external model API.

## Inputs

Typical inputs include:

```text
Session identifier
Clinician-authored or client-provided context
Existing goals or concerns
Prior session notes where appropriate and authorized
Practice policies
Known referral context
Privacy and consent constraints
```

A production adaptation should minimize sensitive information and apply appropriate access controls, retention policies, and professional confidentiality requirements.

## Outputs and artifact flow

The sample workflow contains artifacts such as:

```text
notes/SES-5001_intake.md
notes/SES-5001_session_plan.md
resources/SES-5001_psychoeducation.md
notes/SES-5001_skills.md
notes/SES-5001_risk_prompts.md
notes/SES-5001_referral.md
drafts/SES-5001_notes_template.md
exports/SES-5001_practice_pack.md
```

These artifacts are preparation material. They are not diagnoses, prescriptions, treatment orders, or independent clinical records unless a qualified professional reviews and adopts them through the appropriate workflow.

## Licensed-clinician gate

The repository includes `checklists/clinician_gate.md` as the final boundary before client use.

A qualified reviewer should verify factual accuracy, appropriateness of psychoeducation and skill suggestions, unresolved risk concerns, referral needs, privacy, documentation requirements, and whether the proposed material fits the clinician's actual assessment and treatment plan.

Passing `--ship` records a human review decision within the reference workflow. It does not delegate clinical responsibility to the system.

## Clinical and safety boundaries

A production adaptation should not autonomously:

- diagnose a mental-health condition
- determine or prescribe treatment
- prescribe or modify medication
- make involuntary-treatment decisions
- make emergency or crisis determinations without qualified human involvement
- replace professional risk assessment
- disclose confidential information outside authorized workflows
- send client-facing clinical guidance without the configured review process

## Failure handling

The system should fail closed when critical context is missing, when risk-related information is ambiguous, when a referral question exceeds the configured scope, or when suggested material conflicts with clinician judgment or practice policy.

A referral or escalation outcome is a valid result. The workflow should not force every session into a completed practice pack when professional review is required earlier.

## How to use this repository as a reference

Reusable patterns include:

- explicit separation of intake, planning, education, skills, risk, referral, and documentation roles
- sensitive-domain human review as a first-class orchestration stage
- preparation-only artifacts rather than autonomous clinical decisions
- file-backed session workflow
- visible risk and referral handoffs
- offline execution for architecture and regression testing

## Extension points

A professionally governed implementation can add:

- secure EHR or practice-management integration
- structured consent controls
- role-based access
- clinician-authored treatment-plan context
- approved psychoeducation libraries
- validated assessment tools used under professional protocols
- referral directories
- privacy-preserving audit logs
- documentation templates
- supervision workflows
- institution-specific escalation rules
- data-retention and deletion controls

## Evaluation strategy

Useful evaluation dimensions include factual extraction accuracy, unsupported clinical-claim rate, quality of session organization, appropriateness of educational-resource selection, risk-prompt coverage, referral sensitivity, privacy compliance, clinician correction rate, and correct enforcement of the clinician gate.

## Appropriate use

Good uses include clinical-workflow education, practice-operations prototyping, documentation architecture, clinician-supervised preparation, and research into governed multi-agent systems for sensitive professional domains.

## Design principle

Psychology practice support combines organization, education, documentation, risk awareness, and professional judgment. Those responsibilities should not be collapsed into a single automated clinical voice. Separating them into specialized agents preserves clearer boundaries around what the system may prepare and what only a qualified clinician may decide.
