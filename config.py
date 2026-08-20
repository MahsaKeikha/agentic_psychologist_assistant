from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

ROOT = Path(__file__).resolve().parent / "examples" / "sample_practice"
SESSIONS_DIR = ROOT / "sessions"
NOTES_DIR = ROOT / "notes"
DRAFTS_DIR = ROOT / "drafts"
EXPORTS_DIR = ROOT / "exports"
RESOURCES_DIR = ROOT / "resources"
CHECKLISTS_DIR = Path(__file__).resolve().parent / "checklists"

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
TEMPERATURE = 0.25


@dataclass
class AgentConfig:
    root: Path = field(default_factory=lambda: ROOT)
    model: str = DEFAULT_MODEL
    max_tokens: int = MAX_TOKENS
    temperature: float = TEMPERATURE
    offline: bool = True
    api_key: Optional[str] = None

    def ensure_dirs(self) -> None:
        for d in (SESSIONS_DIR, NOTES_DIR, DRAFTS_DIR, EXPORTS_DIR, RESOURCES_DIR):
            d.mkdir(parents=True, exist_ok=True)
