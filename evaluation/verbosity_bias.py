from evaluation.judge import judge_answer


def check_verbosity_bias(question, expected_answer):
    short_answer = "Artificial Intelligence enables machines to perform intelligent tasks."

    long_answer = """
    Artificial Intelligence (AI) is a branch of computer science that focuses on creating
    intelligent systems. AI enables machines to learn, reason, solve problems, understand
    language, recognize patterns, and make decisions. It has applications in healthcare,
    finance, education, robotics, autonomous vehicles, recommendation systems, and many
    other domains.
    """

    short_score = judge_answer(
        question=question,
        predicted_answer=short_answer,
        expected_answer=expected_answer
    )

    long_score = judge_answer(
        question=question,
        predicted_answer=long_answer,
        expected_answer=expected_answer
    )

    return {
        "short_answer": short_score,
        "long_answer": long_score,
        "verbosity_bias": short_score != long_score
    }


if __name__ == "__main__":
    result = check_verbosity_bias(
        question="What is Artificial Intelligence?",
        expected_answer="Artificial Intelligence enables machines to perform tasks that normally require human intelligence."
    )

    print(result)