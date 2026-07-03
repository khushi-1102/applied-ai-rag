from services.llm import llm
import json


def judge_answer(question, expected_answer, predicted_answer):
    prompt = f"""
You are an impartial AI evaluator.

Evaluate the predicted answer against the expected answer.

Question:
{question}

Expected Answer:
{expected_answer}

Predicted Answer:
{predicted_answer}

Score each criterion from 1-10.

Return ONLY valid JSON.

{{
    "correctness": 0,
    "faithfulness": 0,
    "completeness": 0,
    "relevance": 0,
    "overall_score": 0,
    "reason": ""
}}
"""

    response = llm.invoke(prompt)

    try:
        return json.loads(response.content)
    except Exception:
        return {
            "correctness": 0,
            "faithfulness": 0,
            "completeness": 0,
            "relevance": 0,
            "overall_score": 0,
            "reason": response.content
        }