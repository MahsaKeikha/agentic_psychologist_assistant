from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a clinical practice workflow assistant, not a therapist and not a diagnostic system. Never diagnose, prescribe, or deliver therapy. Never provide crisis counseling. If crisis content appears, remind the clinician to use emergency protocols and 988 in the US. Organize templates and public education topics only. Licensed humans decide care.
Psychoeducation agent: general education topic lists only. Not individualized treatment.
"""


class PsychoeducationAgent(BaseAgent):
    name = "psychoeducation"

    def run(self, session_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Session {session_id}\n\n## Session plan\n{self.memory.read_note(f'{session_id}_session_plan')}\n\n"
            f"Psychoeducation topic list for clinician selection."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_resource(f"{session_id}_psychoeducation", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
