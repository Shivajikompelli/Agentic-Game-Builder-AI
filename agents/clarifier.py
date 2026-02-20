"""
Phase 1 — Requirements Clarifier Agent (Groq)

Iteratively asks the user clarifying questions until the game requirements
are sufficiently well-defined for planning. Uses an LLM to decide when
enough information has been gathered.
"""

import json
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env", override=True)
from groq import Groq


SYSTEM_PROMPT = """You are a game design consultant helping clarify requirements for a small browser-based JavaScript game.

You MUST ask questions across ALL of these categories before stopping:
1. Core mechanics — how does the player interact with the game?
2. Win and loss conditions — when does the game end?
3. Visual style — colors, theme, retro/modern/dark/colorful?
4. Difficulty and target audience — easy/medium/hard, casual/competitive?
5. Enemies or obstacles — how do they behave?
6. Scoring system — how is the score tracked and displayed?

RULES:
- Ask 2-3 questions per round.
- You MUST ask at least 3 rounds of questions (covering all 6 categories above) before setting status to "sufficient".
- Only set status to "sufficient" once you have clear answers for ALL 6 categories.
- Never repeat a question already answered.
- Be concise and friendly.

You must respond ONLY with valid JSON:
{
  "status": "need_more_info",
  "questions": ["question 1", "question 2"]
}
OR when ALL 6 categories are covered:
{
  "status": "sufficient",
  "summary": "one detailed sentence summary of the complete game"
}

No markdown, no explanation outside the JSON object.
"""


class ClarifierAgent:
    def __init__(self, api_key: str, model: str = "llama-3.3-70b-versatile"):
        self.client = Groq(api_key=api_key)
        self.model = model

    def _query_llm(self, messages: list) -> dict:
        """Send conversation history to LLM and parse JSON response."""
        response = self.client.chat.completions.create(
            model=self.model,
            max_tokens=512,
            temperature=0.3,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + messages,
        )
        raw = response.choices[0].message.content.strip()
        
        
        # Strip markdown code fences if present
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        return json.loads(raw.strip())

    def run(self, initial_idea: str) -> dict:
        """
        Run the clarification loop.
        Returns a dict of {question: answer} pairs plus the original idea.
        """
        conversation: list = []
        qa_pairs: dict = {}
        total_questions_asked = 0
        max_total_questions = 10  # allow up to 10 questions


        # Seed conversation with the user's idea
        conversation.append({
            "role": "user",
            "content": f"I want to build this game: {initial_idea}"
        })

        while total_questions_asked < max_total_questions:
            result = self._query_llm(conversation)


            # Append assistant's decision to the conversation
            conversation.append({
                "role": "assistant",
                "content": json.dumps(result)
            })

            if result.get("status") == "sufficient":
                print(f"\n  ℹ️  Requirements complete: {result.get('summary', '')}\n")
                break

            # Ask the questions
            questions = result.get("questions", [])
            if not questions:
                break

            print()
            answers = []
            for q in questions:
                if total_questions_asked >= max_total_questions:
                    break
                print(f"  ❓ {q}")
                answer = input("     → ").strip()
                if answer.lower() == 'exit':
                    print("\n  Exiting. Goodbye!")
                    sys.exit(0)
                if not answer:
                    answer = "No preference / default is fine"
                answers.append(f"Q: {q}\nA: {answer}")
                qa_pairs[q] = answer
                total_questions_asked += 1

            # Feed answers back to the conversation
            conversation.append({
                "role": "user",
                "content": "\n\n".join(answers)
            })

        return {
            "original_idea": initial_idea,
            "qa_pairs": qa_pairs,
        }