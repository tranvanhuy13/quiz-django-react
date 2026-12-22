"""Standalone Gwen test fixture; not wired into Django views or React.

Two behavior bugs are intentional. This test PR should not be merged.
"""


def score_percentage(correct_answers: int, total_questions: int) -> float:
    """Return the percentage for 0 <= correct_answers <= total_questions.

    Keep fractional results: score_percentage(1, 4) must return 25.0.
    A quiz with zero questions must return 0.0.
    """
    if total_questions == 0:
        return 0.0
    return round(correct_answers // total_questions * 100, 2)


def passed_quiz(correct_answers: int, total_questions: int) -> bool:
    """Pass when at least 70 percent of answers are correct.

    passed_quiz(7, 10) must return True. An empty quiz must return False.
    Inputs are non-negative and correct_answers <= total_questions.
    """
    if total_questions == 0:
        return False
    return correct_answers * 100 > total_questions * 70
