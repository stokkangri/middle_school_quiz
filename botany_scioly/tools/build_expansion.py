#!/usr/bin/env python3
"""Build original Division B questions and optionally merge them into the bank.

  python3 tools/build_expansion.py
  python3 tools/add_questions.py tools/expansion.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import expansion_a  # noqa: F401
import expansion_b  # noqa: F401
import expansion_c  # noqa: F401
import expansion_d  # noqa: F401
import expansion_e  # noqa: F401
from expansion_lib import QUESTIONS

TOPICS = {
    "plant_cells", "roots", "stems", "leaves", "spores", "flowers_seeds", "growth",
    "transport", "plant_groups", "history", "genetics", "photosynthesis", "taxonomy",
    "evolution", "cycles", "plant_uses", "competition", "gmos", "food_products", "diseases",
}
DIFFICULTIES = {"easy", "medium", "hard"}


def problems(question: dict) -> list[str]:
    found = []
    if question["topic"] not in TOPICS:
        found.append("bad topic")
    if question["difficulty"] not in DIFFICULTIES:
        found.append("bad difficulty")
    kind = question["type"]
    if kind in {"multiple_choice", "multi_select", "data_analysis"}:
        options = question.get("options") or []
        if len(options) < 2:
            found.append("needs options")
        answers = question["answer"] if isinstance(question["answer"], list) else [question["answer"]]
        for answer in answers:
            if answer not in options:
                found.append(f"answer not in options: {answer}")
    if kind == "true_false" and not isinstance(question["answer"], bool):
        found.append("true/false answer must be boolean")
    if kind == "free_response":
        accept = [a.lower() for a in question.get("accept", [])]
        if question["answer"].lower() not in accept:
            found.append("answer missing from accept")
    if kind == "data_analysis" and "chart" not in question:
        found.append("missing chart")
    return found


def main() -> None:
    ids = [q["id"] for q in QUESTIONS]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate ids inside the expansion")
    bad = []
    for question in QUESTIONS:
        issue = problems(question)
        if issue:
            bad.append(f"{question['id']}: {', '.join(issue)}")
    if bad:
        raise SystemExit("\n".join(bad))
    dest = TOOLS / "expansion.json"
    dest.write_text(json.dumps(QUESTIONS, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(QUESTIONS)} questions to {dest.name}")


if __name__ == "__main__":
    main()
