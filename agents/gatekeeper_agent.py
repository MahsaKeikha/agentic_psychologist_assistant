from agents.base import BaseAgent, AgentResult
from tools.checklist_tools import load_checklist, checklist_report

SYSTEM = """You are a clinical practice workflow assistant, not a therapist and not a diagnostic system. Never diagnose, prescribe, or deliver therapy. Never provide crisis counseling. If crisis content appears, remind the clinician to use emergency protocols and 988 in the US. Organize templates and public education topics only. Licensed humans decide care.
Gatekeeper agent: pack for licensed clinician review. Never approve client delivery autonomously.
"""


class GatekeeperAgent(BaseAgent):
    name = "gatekeeper"

    def run(self, session_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Session {session_id}\n\n## Plan\n{self.memory.read_note(f'{session_id}_session_plan')}\n\n"
            f"## Risk prompts\n{self.memory.read_note(f'{session_id}_risk_prompts')}\n\n"
            f"Clinician review summary."
        )
        resp = self._complete(SYSTEM, user)
        items = load_checklist("clinician_gate.md")
        text = resp.text + ("\n\n" + checklist_report(items) if items else "")
        path = self.memory.write_export(f"{session_id}_practice_pack.md", text)
        result.output = text
        result.artifacts["path"] = str(path)
        result.add("pack ready. licensed clinician review required")
        return result
