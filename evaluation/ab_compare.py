from evaluation.judge import judge_answer


def compare_answers(question, expected_answer, answer_a, answer_b):
    """
    Compare two answers using the LLM Judge.
    """

    score_a = judge_answer(
        question=question,
        expected_answer=expected_answer,
        predicted_answer=answer_a
    )

    score_b = judge_answer(
        question=question,
        expected_answer=expected_answer,
        predicted_answer=answer_b
    )

    winner = "A"

    if score_b["overall_score"] > score_a["overall_score"]:
        winner = "B"

    return {
        "Config A": score_a,
        "Config B": score_b,
        "Winner": winner
    }


if __name__ == "__main__":

    question = "What is Artificial Intelligence?"

    expected = "Artificial Intelligence enables machines to perform tasks that normally require human intelligence."

    answer_a = "AI enables machines to perform tasks requiring human intelligence."

    answer_b = """
Artificial Intelligence (AI) is a branch of computer science that develops systems capable of
learning, reasoning, decision making, natural language understanding, pattern recognition,
and performing tasks that normally require human intelligence.
"""

    result = compare_answers(
        question,
        expected,
        answer_a,
        answer_b
    )

    print(result)