"""
Phase 3 — Builder Agent (Groq)

Uses the structured game plan to generate three runnable files:
  - index.html
  - style.css
  - game.js

Each file is generated with a targeted prompt so the LLM can focus.
"""

from groq import Groq
import os
from dotenv import load_dotenv
load_dotenv()


# ─── Shared context injected into every builder prompt ───────────────────────
BUILDER_SYSTEM = """You are an expert game developer specialising in browser-based games
using vanilla JavaScript with the HTML5 Canvas API.

Rules:
- Output ONLY the raw file content — no markdown fences, no explanations, no preamble.
- The game must run locally by opening index.html in a browser (no build step, no npm).
- Use clean, readable, well-commented code.
- Use requestAnimationFrame for the game loop.
- Implement a simple state machine: menu → playing → game_over (and win if applicable).
- The game must be fully playable: start state, gameplay loop, and end state.
- All three files must work together as-is.
"""


class BuilderAgent:
    def __init__(self, api_key: str, model: str = "llama-3.3-70b-versatile"):
        self.client = Groq(api_key=api_key)
        self.model = model

    # ── Internal helpers ──────────────────────────────────────────────────────

    def _call(self, prompt: str, max_tokens: int = 4096) -> str:
        """Single LLM call, returns raw text."""
        response = self.client.chat.completions.create(
            model=self.model,
            max_tokens=max_tokens,
            temperature=0.2,
            messages=[
                {"role": "system", "content": BUILDER_SYSTEM},
                {"role": "user", "content": prompt},
            ],
        )
        raw = response.choices[0].message.content.strip()
        # Strip accidental markdown fences
        if raw.startswith("```"):
            lines = raw.split("\n")
            # Remove first and last fence lines
            lines = lines[1:]
            if lines and lines[-1].strip().startswith("```"):
                lines = lines[:-1]
            raw = "\n".join(lines)
        return raw.strip()

    def _plan_to_text(self, plan: dict) -> str:
        """Convert the plan dict to a human-readable summary for prompts."""
        mechanics = plan.get("mechanics", {})
        controls = plan.get("controls", {})
        visuals = plan.get("visuals", {})
        entities = plan.get("entities", [])
        size = visuals.get("canvas_size", {"width": 800, "height": 600})

        entity_lines = "\n".join(
            f"  - {e['name']}: {e['description']}" for e in entities
        )
        kb = controls.get("keyboard", {})
        control_lines = "\n".join(f"  - {k}: {v}" for k, v in kb.items())

        return f"""
Game Title     : {plan.get('title')}
Genre          : {plan.get('genre')}
Description    : {plan.get('description')}

Mechanics:
  Core loop    : {mechanics.get('core_loop')}
  Win          : {mechanics.get('win_condition')}
  Lose         : {mechanics.get('lose_condition')}
  Player acts  : {', '.join(mechanics.get('player_actions', []))}

Controls:
{control_lines}

Entities:
{entity_lines}

Visuals:
  Style        : {visuals.get('style')}
  Canvas size  : {size['width']} x {size['height']}
  Colors       : {', '.join(visuals.get('color_palette', []))}

Game States    : {', '.join(plan.get('game_states', []))}
Scoring        : {plan.get('scoring')}
Difficulty     : {plan.get('difficulty')}

Implementation notes:
{chr(10).join('  - ' + n for n in plan.get('implementation_notes', []))}
""".strip()

    # ── File generators ───────────────────────────────────────────────────────

    def _build_html(self, plan: dict, plan_text: str) -> str:
        size = plan.get("visuals", {}).get("canvas_size", {"width": 800, "height": 600})
        prompt = f"""Generate ONLY the complete contents of index.html for this game:

{plan_text}

Requirements:
- Valid HTML5 boilerplate with <!DOCTYPE html>
- Title tag set to "{plan.get('title', 'Game')}"
- A <canvas id="gameCanvas" width="{size['width']}" height="{size['height']}"></canvas> element
- Link to style.css in the <head>
- Load game.js as the LAST <script> tag before </body>
- No inline JS or CSS
- Center the canvas on the page

Output raw HTML only. No markdown. No explanation."""
        return self._call(prompt, max_tokens=800)

    def _build_css(self, plan: dict, plan_text: str) -> str:
        colors = plan.get("visuals", {}).get("color_palette", ["#1a1a2e", "#ffffff"])
        bg = colors[0] if colors else "#1a1a2e"
        prompt = f"""Generate ONLY the complete contents of style.css for this game:

{plan_text}

Requirements:
- Reset default margins/padding (margin: 0; padding: 0; box-sizing: border-box)
- Body background: {bg}
- Center #gameCanvas both horizontally and vertically using flexbox
- Add a subtle box-shadow on the canvas for polish
- Keep it under 40 lines

Output raw CSS only. No markdown. No explanation."""
        return self._call(prompt, max_tokens=400)

    def _build_js(self, plan: dict, plan_text: str) -> str:
        size = plan.get("visuals", {}).get("canvas_size", {"width": 800, "height": 600})
        mechanics = plan.get("mechanics", {})
        controls_kb = plan.get("controls", {}).get("keyboard", {})
        entities = plan.get("entities", [])
        colors = plan.get("visuals", {}).get("color_palette", [])
        game_states = plan.get("game_states", ["menu", "playing", "game_over"])

        control_lines = "\n".join(f"  - {k}: {v}" for k, v in controls_kb.items())
        entity_lines = "\n".join(f"  - {e['name']}: {e['description']}" for e in entities)

        prompt = f"""Generate ONLY the complete, fully working contents of game.js for this game:

{plan_text}

Technical requirements:
1. Use vanilla JavaScript with Canvas 2D API on a {size['width']}x{size['height']} canvas (id="gameCanvas")
2. Use requestAnimationFrame for the game loop
3. Implement these exact game states with a currentState variable: {', '.join(game_states)}
4. Implement these keyboard controls:
{control_lines}
5. Implement these entities:
{entity_lines}
6. Scoring: {plan.get('scoring', 'display score on screen')}
7. Win condition: {mechanics.get('win_condition')}
8. Lose condition: {mechanics.get('lose_condition')}
9. Use these colors from the palette: {', '.join(colors)}
10. Show a MENU screen (press Enter/Space to start) with game title and instructions
11. Show a GAME OVER screen with final score and "Press R to restart"
12. Add clear section comments (// === GAME STATE === etc.)
13. The code must be 100% complete — no TODOs, no placeholders, no stubs

Output raw JavaScript only. No markdown fences. No explanation before or after the code."""
        return self._call(prompt, max_tokens=6000)

    # ── Public entry point ────────────────────────────────────────────────────

    def run(self, plan: dict, requirements: dict) -> dict[str, str]:
        """Generate all three game files. Returns filename → content dict."""
        plan_text = self._plan_to_text(plan)

        print("Generating style.css ...")
        css = self._build_css(plan, plan_text)

        print("Generating index.html ...")
        html = self._build_html(plan, plan_text)

        print("Generating game.js (this may take a moment) ...")
        js = self._build_js(plan, plan_text)

        return {
            "index.html": html,
            "style.css": css,
            "game.js": js,
        }
