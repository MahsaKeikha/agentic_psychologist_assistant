#!/usr/bin/env python3
from __future__ import annotations
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import AgentConfig
from orchestrator import SessionOrchestrator


def main() -> int:
    p = argparse.ArgumentParser(
        description="Psychology practice workflow assistant (not therapy, not diagnosis)"
    )
    p.add_argument("--session", required=True, help="Session id, e.g. SES-5001")
    p.add_argument("--offline", action="store_true", default=True)
    p.add_argument("--live", action="store_true")
    p.add_argument("--ship", action="store_true")
    args = p.parse_args()
    config = AgentConfig(offline=not args.live, api_key=os.getenv("ANTHROPIC_API_KEY"))
    orch = SessionOrchestrator(config)
    print(f"Session: {args.session} | offline={config.offline}")
    print("NOTICE: Not therapy or diagnosis. Licensed clinician review required.")
    print("Crisis: emergency services or 988 Suicide and Crisis Lifeline (US).")
    report = orch.run(args.session, ship=args.ship)
    print("\n=== REPORT ===")
    for s in report.steps:
        print(" -", s)
    print("ok:", report.ok)
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
