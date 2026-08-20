from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict, Optional
from config import AgentConfig, DEFAULT_MODEL, MAX_TOKENS


@dataclass
class LLMResponse:
    text: str
    model: str
    offline: bool
    usage: Dict[str, int]


class LLMClient:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.offline = config.offline or not (config.api_key or os.getenv("ANTHROPIC_API_KEY"))
        self._client = None
        if not self.offline:
            try:
                import anthropic
                self._client = anthropic.Anthropic(
                    api_key=config.api_key or os.getenv("ANTHROPIC_API_KEY")
                )
            except Exception:
                self.offline = True

    def complete(self, system: str, user: str, **kwargs) -> LLMResponse:
        if self.offline:
            return self._offline(system, user)
        model = kwargs.get("model") or self.config.model or DEFAULT_MODEL
        msg = self._client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens") or self.config.max_tokens or MAX_TOKENS,
            temperature=self.config.temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        text = "".join(b.text for b in msg.content if hasattr(b, "text"))
        return LLMResponse(
            text=text, model=model, offline=False,
            usage={
                "input_tokens": getattr(msg.usage, "input_tokens", 0),
                "output_tokens": getattr(msg.usage, "output_tokens", 0),
            },
        )

    def _offline(self, system: str, user: str) -> LLMResponse:
        role = "general"
        s = system.lower()
        for key in ("intake", "session", "psycho", "skills", "risk", "referral", "notes", "gate"):
            if key in s:
                role = {
                    "session": "session_plan",
                    "psycho": "psychoeducation",
                    "skills": "skills_ideas",
                    "risk": "risk_prompts",
                    "notes": "notes_template",
                    "gate": "gatekeeper",
                }.get(key, key)
                break
        m = re.search(r"(SES-\d+)", user)
        sid = m.group(1) if m else "SES-XXXX"
        templates = {
            "intake": (
                f"## Intake structure ({sid})\n"
                f"- Organize only facts written in the session file\n"
                f"- List missing information as questions for the clinician\n"
                f"- Not a diagnosis\n"
            ),
            "session_plan": (
                f"## Session agenda template ({sid})\n"
                f"- Check in\n- Agenda agreement\n- Main focus (clinician chosen)\n"
                f"- Skills practice if appropriate\n- Closing and safety if indicated by clinician\n"
            ),
            "psychoeducation": (
                f"## Psychoeducation topic list ({sid})\n"
                f"- Stress response basics (general education)\n"
                f"- Sleep hygiene overview (public health level)\n"
                f"- Clinician selects and adapts; not individualized treatment\n"
            ),
            "skills_ideas": (
                f"## Optional practice ideas for clinician review ({sid})\n"
                f"- Breathing pacing (non medical)\n"
                f"- Activity scheduling outline\n"
                f"- Clinician must approve before client use\n"
            ),
            "risk_prompts": (
                f"## Professional screening reminders ({sid})\n"
                f"- Clinician uses validated tools and clinical judgment\n"
                f"- Crisis: local emergency services or 988 (US)\n"
                f"- This software does not perform risk assessment\n"
            ),
            "referral": (
                f"## Referral process notes ({sid})\n"
                f"- Consider specialist referral when scope exceeded\n"
                f"- Document rationale in the clinical record (human)\n"
            ),
            "notes_template": (
                f"## Note headings template ({sid})\n"
                f"- Presenting concerns (client words)\n- Interventions used\n"
                f"- Plan\n- Risk discussion if any (clinician)\n"
            ),
            "gatekeeper": (
                f"## Gatekeeper ({sid})\n"
                f"- Pack for licensed clinician review only\n"
                f"- Not approved for autonomous client delivery\n"
            ),
            "general": f"[offline psychology assistant] {user[:200]}\n",
        }
        text = templates.get(role, templates["general"])
        return LLMResponse(
            text=text, model="offline-standin", offline=True,
            usage={"input_tokens": 0, "output_tokens": len(text.split())},
        )
