from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from config import AgentConfig
from memory import SessionMemory
from llm_client import LLMClient
from agents.intake_agent import IntakeAgent
from agents.session_agent import SessionPlanAgent
from agents.psychoeducation_agent import PsychoeducationAgent
from agents.skills_agent import SkillsIdeasAgent
from agents.risk_agent import RiskPromptsAgent
from agents.referral_agent import ReferralAgent
from agents.notes_agent import NotesTemplateAgent
from agents.gatekeeper_agent import GatekeeperAgent


@dataclass
class SessionRunReport:
    session_id: str
    steps: List[str] = field(default_factory=list)
    ok: bool = True

    def log(self, msg: str) -> None:
        self.steps.append(msg)
        print(f"[psych-assist] {msg}")


class SessionOrchestrator:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.config.ensure_dirs()
        self.memory = SessionMemory()
        self.llm = LLMClient(self.config)
        self.intake = IntakeAgent(self.config, self.memory, self.llm)
        self.session_plan = SessionPlanAgent(self.config, self.memory, self.llm)
        self.psychoeducation = PsychoeducationAgent(self.config, self.memory, self.llm)
        self.skills = SkillsIdeasAgent(self.config, self.memory, self.llm)
        self.risk = RiskPromptsAgent(self.config, self.memory, self.llm)
        self.referral = ReferralAgent(self.config, self.memory, self.llm)
        self.notes = NotesTemplateAgent(self.config, self.memory, self.llm)
        self.gatekeeper = GatekeeperAgent(self.config, self.memory, self.llm)

    def run(self, session_id: str, *, ship: bool = False) -> SessionRunReport:
        report = SessionRunReport(session_id=session_id)
        pipeline = [
            ("intake", lambda: self.intake.run(session_id)),
            ("session_plan", lambda: self.session_plan.run(session_id)),
            ("psychoeducation", lambda: self.psychoeducation.run(session_id)),
            ("skills_ideas", lambda: self.skills.run(session_id)),
            ("risk_prompts", lambda: self.risk.run(session_id)),
            ("referral", lambda: self.referral.run(session_id)),
            ("notes_template", lambda: self.notes.run(session_id)),
            ("gatekeeper", lambda: self.gatekeeper.run(session_id)),
        ]
        for name, fn in pipeline:
            r = fn()
            report.log(f"{name}: {'ok' if r.ok else 'FAIL'}")
            if not r.ok:
                report.ok = False
                return report
        if ship:
            self.memory.write_export(
                f"{session_id}_CLINICIAN_APPROVED.txt",
                (
                    f"Licensed clinician approved materials related to {session_id}.\n"
                    f"Not an autonomous therapy system. Follow professional and ethical rules.\n"
                ),
            )
            report.log("CLINICIAN APPROVED flag written")
        else:
            report.log("HUMAN CLINICIAN GATE: review practice_pack.md then --ship only after clinical review")
        return report
