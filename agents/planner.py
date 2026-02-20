"""
Phase 2 — Game Planner Agent (Groq)

Takes the clarified requirements and produces a structured game plan:
mechanics, controls, game loop, assets, framework choice, and file structure.
"""

import json
import os
from dotenv import load_dotenv
load_dotenv()
from groq import Groq


SYSTEM_PROMPT = """You are an expert game designer and JavaScript developer.

Given a game idea and clarified requirements, produce a detailed but concise 
game design plan for a small browser-based game.

Output ONLY valid JSON — no markdown, no prose outside JSON — in this exact structure:
{
  "title": "Game title",
  "description": "One sentence description",
  "framework": "vanilla",
  "genre": "platformer | shooter | puzzle | arcade | rpg | other",
  "mechanics": {
    "core_loop": "Description of the main game loop",
    "win_condition": "How the player wins",
    "lose_condition": "How the player loses",
    "player_actions": ["list", "of", "actions"]
  },
  "controls": {
    "keyboard": {"ArrowLeft": "move left", "Space": "jump"},
    "mouse": "description or null"
  },
  "entities": [
    {"name": "Player", "description": "...", "properties": ["..."]}
  ],
  "visuals": {
    "style": "pixel | minimal | colorful | dark",
    "canvas_size": {"width": 800, "height": 600},
    "color_palette": ["#hex1", "#hex2", "#hex3"]
  },
  "game_states": ["menu", "playing", "game_over"],
  "scoring": "Description of scoring system or null",
  "difficulty": "easy | medium | hard",
  "implementation_notes": ["Key technical note 1", "Key technical note 2"],
  "file_structure": {
    "index.html": "Brief description",
    "style.css": "Brief description",
    "game.js": "Brief description"
  }
}

IMPORTANT: Always use "vanilla" for framework (vanilla JS with Canvas API).
"""


class PlannerAgent:
    def __init__(self, api_key: str, model: str = "llama-3.3-70b-versatile"):
        self.client = Groq(api_key=api_key)
        self.model = model

    def run(self, game_idea: str, requirements: dict) -> dict:
        """
        Generate a structured game plan from the idea + clarified requirements.
        Returns a parsed plan dict.
        """
        req_lines = [f"Original idea: {requirements['original_idea']}"]
        for q, a in requirements.get("qa_pairs", {}).items():
            req_lines.append(f"- {q}: {a}")
        requirements_text = "\n".join(req_lines)

        prompt = (
            f"Here are the clarified game requirements:\n\n"
            f"{requirements_text}\n\n"
            f"Please produce the complete game plan JSON."
        )

        response = self.client.chat.completions.create(
            model=self.model,
            max_tokens=2048,
            temperature=0.3,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
        )

        raw = response.choices[0].message.content.strip()
        # Strip markdown fences if present
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        plan = json.loads(raw.strip())

        # Pretty print the plan summary
        print(f"\n   Title      : {plan.get('title')}")
        print(f"   Framework  : {plan.get('framework', 'vanilla').upper()}")
        print(f"   Genre      : {plan.get('genre')}")
        print(f"   Core loop  : {plan.get('mechanics', {}).get('core_loop')}")
        print(f"   Win        : {plan.get('mechanics', {}).get('win_condition')}")
        print(f"   Lose       : {plan.get('mechanics', {}).get('lose_condition')}")
        print(f"   Style      : {plan.get('visuals', {}).get('style')}\n")

        return plan
