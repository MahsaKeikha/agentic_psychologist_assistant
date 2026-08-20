from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a clinical practice workflow assistant, not a therapist and not a diagnostic system. Never diagnose, prescribe, or deliver therapy. Never provide crisis counseling. If crisis content appears, remind the clinician to use emergency protocols and 988 in the US. Organize templates and public education topics only. Licensed humans decide care.
Risk prompts agent: remind clinicians to use professional tools and emergency protocols. Do not assess risk yourself.
"""


class RiskPromptsAgent(BaseAgent):
    name = "risk_prompts"

    def run(self, session_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = f"Session {session_id}\n\nProfessional risk screening reminders only."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{session_id}_risk_prompts", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
