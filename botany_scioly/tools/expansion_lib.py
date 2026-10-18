"""Helpers for original Division B practice questions."""

from __future__ import annotations

QUESTIONS: list[dict] = []
_n = 0


def _add(topic: str, kind: str, difficulty: str, question: str, explanation: str, **extra) -> None:
    global _n
    _n += 1
    item = {
        "id": f"exp-{topic}-{_n:03d}",
        "type": kind,
        "difficulty": difficulty,
        "topic": topic,
        "question": question,
        "explanation": explanation,
    }
    item.update(extra)
    QUESTIONS.append(item)


def mc(topic, difficulty, question, options, answer, explanation):
    _add(topic, "multiple_choice", difficulty, question, explanation, options=options, answer=answer)


def tf(topic, difficulty, question, answer, explanation):
    _add(topic, "true_false", difficulty, question, explanation, answer=answer)


def multi(topic, difficulty, question, options, answer, explanation):
    _add(topic, "multi_select", difficulty, question, explanation, options=options, answer=answer)


def free(topic, difficulty, question, answer, accept, explanation):
    _add(topic, "free_response", difficulty, question, explanation, answer=answer, accept=accept)


def data(topic, difficulty, question, stimulus, options, answer, chart, explanation):
    _add(
        topic,
        "data_analysis",
        difficulty,
        question,
        explanation,
        stimulus=stimulus,
        options=options,
        answer=answer,
        chart=chart,
    )


def bars(x_label, y_label, pairs):
    return {
        "type": "bar",
        "xLabel": x_label,
        "yLabel": y_label,
        "points": [{"label": label, "value": value} for label, value in pairs],
    }


def line(x_label, y_label, name, pairs):
    return {
        "type": "line",
        "xLabel": x_label,
        "yLabel": y_label,
        "series": [{"name": name, "points": [{"label": label, "value": value} for label, value in pairs]}],
    }
