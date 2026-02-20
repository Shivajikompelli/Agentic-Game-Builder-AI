# 🎮 Agentic Game-Builder AI

An agentic AI system that accepts a natural-language game idea, clarifies requirements through conversation, plans a complete game design, and generates a fully playable HTML/CSS/JavaScript browser game — all without any hard-coded templates.

---

## ✨ Demo Flow

```
User: "A top-down maze game where you collect coins and avoid ghosts"

Phase 1 — Clarify:
  ❓ Should the ghosts follow the player or move randomly?
     → They should follow the player intelligently
  ❓ How many levels do you want?
     → Just one level with increasing speed over time

Phase 2 — Plan:
  🎯 Title: Ghost Maze
  🕹️  Framework: VANILLA
  🎮 Genre: arcade
  📋 Core loop: Navigate maze, collect all coins before ghosts catch you
  🏆 Win: Collect all coins
  💀 Lose: Ghost touches player

Phase 3 — Generate:
  ⚙️  Generating style.css ...
  ⚙️  Generating index.html ...
  ⚙️  Generating game.js ...

  ✅ GAME GENERATED SUCCESSFULLY!
  📁 Output: ./output/index.html
```

---

## 🏗️ Agent Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        main.py (Orchestrator)                   │
│                                                                 │
│   User Input                                                    │
│       │                                                         │
│       ▼                                                         │
│  ┌──────────────────────────────────────────────┐               │
│  │  Phase 1: ClarifierAgent                     │               │
│  │                                              │               │
│  │  • Sends idea to LLM                         │               │
│  │  • LLM decides: need_more_info | sufficient  │               │
│  │  • Asks ≤ 5 targeted questions               │               │
│  │  • Loop stops when LLM is satisfied          │               │
│  │  • Returns: {original_idea, qa_pairs}        │               │
│  └────────────────────┬─────────────────────────┘               │
│                       │                                         │
│                       ▼                                         │
│  ┌──────────────────────────────────────────────┐               │
│  │  Phase 2: PlannerAgent                       │               │
│  │                                              │               │
│  │  • Sends idea + answers to LLM               │               │
│  │  • LLM returns structured JSON plan:         │               │
│  │    - title, genre, framework                 │               │
│  │    - mechanics (loop, win, lose)             │               │
│  │    - controls, entities, visuals             │               │
│  │    - game states, scoring, implementation    │               │
│  │  • Saves game_plan.json to output dir        │               │
│  └────────────────────┬─────────────────────────┘               │
│                       │                                         │
│                       ▼                                         │
│  ┌──────────────────────────────────────────────┐               │
│  │  Phase 3: BuilderAgent                       │               │
│  │                                              │               │
│  │  • Three focused LLM calls:                  │               │
│  │    1. style.css — minimal, clean styles      │               │
│  │    2. index.html — loads CSS + JS            │               │
│  │    3. game.js — complete game logic          │               │
│  │  • Writes files to output directory          │               │
│  └──────────────────────────────────────────────┘               │
└─────────────────────────────────────────────────────────────────┘
```

### Key Design Decisions

| Decision | Choice | Reason |
|---|---|---|
| Model | Groq — `llama-3.3-70b-versatile` | Free tier, extremely fast (300+ tokens/sec), great instruction following |
| LLM API | [Groq](https://console.groq.com) (free) | No cost for development, higher rate limits than OpenAI free tier |
| Clarification control | LLM decides when to stop | Avoids over/under questioning |
| File generation | Separate calls per file | Focused prompts = higher quality output |
| Framework | Always vanilla JS + Canvas | Groq models produce more reliable vanilla JS than Phaser-specific code |
| Output format | Raw files only | Opens directly in browser, no build step |

---

## 🚀 How to Run

### Option A — Run with Docker (recommended)

**1. Build the image**
```bash
docker build -t game-builder-agent .
```

**2. Run the agent**

macOS / Linux:
```bash
docker run -it \
  -e GROQ_API_KEY=your_groq_api_key_here \
  -v $(pwd)/output:/output \
  game-builder-agent
```

Windows (Command Prompt):
```cmd
docker run -it -e GROQ_API_KEY=gsk_your_key_here -v C:\Users\output:/output game-builder-agent
```

Windows (PowerShell):
```powershell
mkdir output
docker run -it -e GROQ_API_KEY=your_groq_api_key_here -v ${PWD}/output:/output game-builder-agent
```

**3. Open your game**
```bash
open output/index.html      # macOS
xdg-open output/index.html  # Linux
start output/index.html     # Windows
```

> The `-v $(pwd)/output:/output` flag mounts a local folder so the generated game files are accessible on your machine after the container exits.

---

### Option B — Run locally (no Docker)

**1. Clone and install**
```bash
git clone <repo-url>
cd game-builder-agent
pip install -r requirements.txt
```

**2. Set your API key (free at [console.groq.com](https://console.groq.com))**
```bash
export GROQ_API_KEY=gsk_...
```

**3. Run**
```bash
python main.py
```

**4. Find your game in `./output/`**

---

## 📁 Project Structure

```
game-builder-agent/
├── main.py               # Orchestrator — ties all 3 phases together
├── agents/
│   ├── clarifier.py      # Phase 1: iterative Q&A until requirements are clear
│   ├── planner.py        # Phase 2: structured JSON game design plan
│   └── builder.py        # Phase 3: generates index.html, style.css, game.js
├── utils/
│   └── display.py        # Console formatting helpers
├── requirements.txt      # Python dependencies (groq)
├── Dockerfile            # Container definition
└── README.md             # This file
```

**Generated output (per run):**
```
output/
├── index.html     # Entry point — open this in a browser
├── style.css      # Styles and layout
├── game.js        # Complete game logic
└── game_plan.json # Structured plan for inspection/debugging
```

---

## ⚖️ Trade-offs Made

### 1. Sequential file generation vs. single monolithic prompt
The builder generates each file in a separate LLM call rather than one massive prompt. This improves focus and output quality at the cost of slightly more API usage and latency. A single prompt for all files often results in one file being under-developed.

### 2. LLM-controlled clarification stopping vs. fixed question count
Rather than always asking exactly N questions, the LLM evaluates whether it has enough information after each round. This is more robust but relies on the LLM's judgement — occasionally it may stop too early for very vague ideas. A hard minimum of 1 question would add safety.

### 3. Single model for all phases
Using `llama-3.3-70b-versatile` for all three phases maximises quality but is slower than using a smaller/faster model for simple tasks (e.g. using `llama-3.1-8b-instant` for CSS generation). This was kept simple for clarity.

### 4. No game validation / sandboxed testing
The generated game.js is not automatically run to verify it works. A production system would spin up a headless browser (Playwright/Puppeteer) to test the game, detect JS errors, and retry generation if needed.

### 5. Vanilla JS or Phaser only
Supporting only two frameworks keeps prompt complexity low. Adding Three.js, PixiJS, or others would require more branching logic in the builder prompts.

---

## 🔮 Improvements with More Time

1. **Automated game validation** — Run the game in a headless browser with Playwright, detect runtime errors, and feed error messages back to the builder for self-correction (retry loop).

2. **Multi-model pipeline** — Use Claude Haiku for simple tasks (CSS, simple edits) and Opus only for complex code generation. Saves ~70% on API costs.

3. **Asset generation** — Integrate an image generation API (DALL-E, Stable Diffusion) to produce sprite sheets and backgrounds based on the visual style plan.

4. **Iterative game refinement** — After generating the game, show a screenshot to the user and allow them to request changes ("make enemies faster", "add a second level") that get applied through targeted patch prompts.

5. **Web UI** — Replace the CLI with a simple web interface (FastAPI + React) so users can interact via browser, see a live preview of the game, and download it as a zip.

6. **Streaming output** — Stream the LLM responses to show code appearing in real time, improving perceived performance for longer generations.

7. **Plan caching** — Cache the game plan and individual file outputs so re-runs with similar inputs avoid redundant API calls.

8. **Test suite** — Unit tests for each agent's JSON output parsing, and integration tests that run the full pipeline with mock LLM responses.

---

## 🔑 Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `GROQ_API_KEY` | ✅ Yes | — | Your free Groq API key (get one at [console.groq.com](https://console.groq.com)) |
| `OUTPUT_DIR` | No | `./output` | Directory where game files are written |

---

## 📋 Requirements

- Python 3.10+
- `groq` Python package
- A free Groq API key ([get one here](https://console.groq.com))
- create a .env file and place groq api key..
