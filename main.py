
"""
Agentic Game-Builder AI
Orchestrates three phases: Clarify → Plan → Build
"""

import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv

# Load .env file from the same directory as this script
load_dotenv(dotenv_path=Path(__file__).parent / ".env", override=True)

from agents.clarifier import ClarifierAgent
from agents.planner import PlannerAgent
from agents.builder import BuilderAgent
from utils.display import print_banner, print_phase, print_success, print_info


def get_game_idea() -> str:
    """Prompt the user for their game idea."""
    print_info("Describe your game idea in natural language.")
    print_info("Example: 'A platformer where a cat collects fish while avoiding dogs'")
    print_info("Type 'exit' to quit.\n")
    idea = input(" Your game idea: ").strip()
    if not idea:
        print("No idea provided. Exiting.")
        sys.exit(1)
    if idea.lower() == 'exit':
        print("Exiting. Goodbye!")
        sys.exit(0)
    return idea


def save_plan(plan: dict, output_dir: Path) -> None:
    """Save the structured plan as JSON for reference."""
    plan_path = output_dir / "game_plan.json"
    with open(plan_path, "w") as f:
        json.dump(plan, f, indent=2)
    print_info(f"Game plan saved to: {plan_path}")


def main():
    print_banner()

    # ── Resolve output directory ──────────────────────────────────────────────
    output_dir = Path(os.environ.get("OUTPUT_DIR", "./output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # ── Check API key ─────────────────────────────────────────────────────────
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("    GROQ_API_KEY not found.")
        print("    Make sure your .env file exists in the project folder with:")
        print("    GROQ_API_KEY=gsk_your_key_here")
        sys.exit(1)

    # Debug: show first 10 chars of key so you can verify it's loading
    print(f"   API Key loaded: {api_key[:10]}...{api_key[-4:]}\n")

    # ═════════════════════════════════════════════════════════════════════════
    # PHASE 0 — Get initial game idea
    # ═════════════════════════════════════════════════════════════════════════
    game_idea = get_game_idea()

    # ═════════════════════════════════════════════════════════════════════════
    # PHASE 1 — Requirements Clarification
    # ═════════════════════════════════════════════════════════════════════════
    print_phase(1, "Requirements Clarification")
    clarifier = ClarifierAgent(api_key=api_key)
    requirements = clarifier.run(game_idea)
    print_info("  Requirements locked in.\n")

    # ═════════════════════════════════════════════════════════════════════════
    # PHASE 2 — Planning
    # ═════════════════════════════════════════════════════════════════════════
    print_phase(2, "Game Planning")
    planner = PlannerAgent(api_key=api_key)
    plan = planner.run(game_idea, requirements)
    save_plan(plan, output_dir)
    print_info("  Plan complete.\n")

    # ═════════════════════════════════════════════════════════════════════════
    # PHASE 3 — Code Generation
    # ═════════════════════════════════════════════════════════════════════════
    print_phase(3, "Generating Game Files")
    builder = BuilderAgent(api_key=api_key)
    files = builder.run(plan, requirements)

    # Write generated files
    for filename, content in files.items():
        filepath = output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print_info(f"   Written: {filepath}")

    # ═════════════════════════════════════════════════════════════════════════
    # Done
    # ═════════════════════════════════════════════════════════════════════════
    print_success(output_dir)


if __name__ == "__main__":
    main()