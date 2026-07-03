from evaluation.judge import judge_answer


def check_position_bias(question, answer_a, answer_b):
    """
    Evaluates whether the judge changes its decision
    when the order of answers is swapped.
    """

    first = judge_answer(
        question=question,
        predicted_answer=answer_a,
        expected_answer=answer_b
    )

    second = judge_answer(
        question=question,
        predicted_answer=answer_b,
        expected_answer=answer_a
    )

    return {
        "first_order": first,
        "second_order": second,
        "position_bias": first != second
    }


if __name__ == "__main__":

    result = check_position_bias(
        question="What is Artificial Intelligence?",
        answer_a="AI enables machines to perform tasks that require human intelligence.",
        answer_b="Artificial Intelligence is a branch of computer science."
    )

    print(result)