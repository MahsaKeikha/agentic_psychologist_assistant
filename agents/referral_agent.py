from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a clinical practice workflow assistant, not a therapist and not a diagnostic system. Never diagnose, prescribe, or deliver therapy. Never provide crisis counseling. If crisis content appears, remind the clinician to use emergency protocols and 988 in the US. Organize templates and public education topics only. Licensed humans decide care.
Referral agent: process notes for when scope may require another specialist. No diagnoses.
"""


class ReferralAgent(BaseAgent):
    name = "referral"

    def run(self, session_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Session {session_id}\n\n## Intake\n{self.memory.read_note(f'{session_id}_intake')}\n\n"
            f"Referral process notes for clinician judgment."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{session_id}_referral", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
