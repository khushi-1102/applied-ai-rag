import json
from pathlib import Path

from services.rag_service import query_rag
from evaluation.judge import judge_answer


QUESTIONS_FILE = "evaluation/questions.json"
RESULTS_FILE = "evaluation/results.json"


def main():

    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        questions = json.load(f)

    results = []

    print("\nRunning Evaluation...\n")

    for item in questions:

        question = item["question"]
        expected = item["expected_answer"]

        prediction = query_rag(question)

        answer = prediction["answer"]

        evaluation = judge_answer(
            question,
            expected,
            answer
        )

        print("=" * 60)
        print("Question:", question)
        print("Correctness :", evaluation["correctness"])
        print("Faithfulness:", evaluation["faithfulness"])
        print("Completeness:", evaluation["completeness"])
        print("Relevance   :", evaluation["relevance"])
        print("Overall     :", evaluation["overall_score"])
        print("Reason      :", evaluation["reason"])

        results.append({
            "question": question,
            "expected_answer": expected,
            "predicted_answer": answer,
            "evaluation": evaluation
        })

    Path("evaluation").mkdir(exist_ok=True)

    with open(RESULTS_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)

    print("\nEvaluation completed.")
    print(f"Results saved to {RESULTS_FILE}")


if __name__ == "__main__":
    main()