# 🎮 Game Builder Agent — Sample Prompts & Answers
# Use these ready-made inputs to run the agent smoothly end-to-end.
# Each section has: Game Idea → Clarification Answers → Expected Output

# ══════════════════════════════════════════════════════════════════
# EXAMPLE 1 — Snake Game (Simple & Classic)
# ══════════════════════════════════════════════════════════════════

GAME IDEA (paste when asked):
  A snake game where you eat apples and grow longer while avoiding walls and yourself

CLARIFICATION ANSWERS (in order if asked):

  Q: What is the target audience / difficulty level?
  A: Casual players, medium difficulty with speed increasing as score goes up

  Q: What are the win and loss conditions?
  A: No win condition, just survive as long as possible. Lose when hitting wall or own body

  Q: Do you have a preferred visual style?
  A: Retro dark theme with neon green snake and bright red apples

EXPECTED OUTPUT:
  - Neon snake on dark background
  - Score displayed top left
  - Speed increases every 5 apples
  - Game over screen with final score and restart option


# ══════════════════════════════════════════════════════════════════
# EXAMPLE 2 — Space Shooter (Action Arcade)
# ══════════════════════════════════════════════════════════════════

GAME IDEA (paste when asked):
  A space shooter where you dodge asteroids and shoot enemy ships to survive

CLARIFICATION ANSWERS (in order if asked):

  Q: What is the target audience / difficulty level?
  A: All ages, medium difficulty, enemies get faster over time

  Q: What are the win and loss conditions?
  A: No win condition, survive as long as possible. Lose when hit by asteroid or enemy

  Q: Do you have a preferred visual style?
  A: Dark space background with colorful neon ships and bright laser bullets

EXPECTED OUTPUT:
  - Player ship at bottom, moves left/right with arrow keys
  - Space bar shoots bullets
  - Asteroids and enemies fall from top
  - Score increases per enemy killed
  - Lives system with 3 lives


# ══════════════════════════════════════════════════════════════════
# EXAMPLE 3 — Brick Breaker (Classic Puzzle)
# ══════════════════════════════════════════════════════════════════

GAME IDEA (paste when asked):
  A brick breaker game where you bounce a ball to destroy all the bricks using a paddle

CLARIFICATION ANSWERS (in order if asked):

  Q: What is the target audience / difficulty level?
  A: Casual players, easy to medium difficulty

  Q: What are the win and loss conditions?
  A: Win by destroying all bricks. Lose when ball falls below the paddle 3 times

  Q: Do you have a preferred visual style?
  A: Colorful bricks with a clean modern minimal look

EXPECTED OUTPUT:
  - Paddle moves with left/right arrow keys
  - Ball bounces off walls, paddle, and bricks
  - Colorful rows of bricks at top
  - 3 lives shown on screen
  - Win screen when all bricks destroyed


# ══════════════════════════════════════════════════════════════════
# EXAMPLE 4 — Maze Game (Top-Down Puzzle)
# ══════════════════════════════════════════════════════════════════

GAME IDEA (paste when asked):
  A top-down maze game where you collect all coins while avoiding patrolling guards

CLARIFICATION ANSWERS (in order if asked):

  Q: What is the target audience / difficulty level?
  A: All ages, medium difficulty

  Q: What are the win and loss conditions?
  A: Win by collecting all coins. Lose when a guard touches you

  Q: Do you have a preferred visual style?
  A: Dark background with bright yellow coins and red guards, pixel style

EXPECTED OUTPUT:
  - Player moves with arrow keys
  - Guards patrol fixed paths
  - Coins scattered around the maze
  - Win screen when all coins collected
  - Game over when guard catches player


# ══════════════════════════════════════════════════════════════════
# EXAMPLE 5 — Flappy Bird Style (Endless Runner)
# ══════════════════════════════════════════════════════════════════

GAME IDEA (paste when asked):
  A flappy bird style game where a rocket flies through gaps between obstacles in space

CLARIFICATION ANSWERS (in order if asked):

  Q: What is the target audience / difficulty level?
  A: Casual players, starts easy and gets harder as score increases

  Q: What are the win and loss conditions?
  A: No win condition, survive as long as possible. Lose when hitting an obstacle or boundary

  Q: Do you have a preferred visual style?
  A: Dark space theme with a glowing rocket and colorful asteroid obstacles

EXPECTED OUTPUT:
  - Press Space to thrust the rocket upward
  - Gravity pulls rocket down
  - Gaps in obstacles scroll from right to left
  - Score increases per obstacle passed
  - Gets faster as score increases


# ══════════════════════════════════════════════════════════════════
# TIPS FOR BEST RESULTS
# ══════════════════════════════════════════════════════════════════

1. Be specific about win/lose conditions — the agent uses these directly in code
2. Mention difficulty style (casual / medium / hard) for better tuning
3. Name specific colors or themes for better visuals (neon, dark, retro, colorful)
4. Keep game ideas simple — one core mechanic works better than many features
5. If the agent asks something not listed above, answer: "No preference, default is fine"
6. Type "exit" at any prompt to safely quit the agent