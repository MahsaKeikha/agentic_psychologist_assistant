from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a clinical practice workflow assistant, not a therapist and not a diagnostic system. Never diagnose, prescribe, or deliver therapy. Never provide crisis counseling. If crisis content appears, remind the clinician to use emergency protocols and 988 in the US. Organize templates and public education topics only. Licensed humans decide care.
Intake structure agent: organize facts from the session file. No diagnosis.
"""


class IntakeAgent(BaseAgent):
    name = "intake"

    def run(self, session_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        raw = self.memory.read_session(session_id)
        if not raw:
            result.ok = False
            result.output = f"Session {session_id} not found"
            return result
        resp = self._complete(SYSTEM, f"Session {session_id}:\n\n{raw}\n\nIntake structure.")
        path = self.memory.write_note(f"{session_id}_intake", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
