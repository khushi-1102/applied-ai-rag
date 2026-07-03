from services.llm import llm


def faithfulness(question, answer, context):
    prompt = f"""
You are an evaluation assistant.

Question:
{question}

Context:
{context}

Answer:
{answer}

Score the answer's faithfulness to the context from 1-10.

Return ONLY the score.
"""

    response = llm.invoke(prompt)

    return response.content.strip()


def answer_relevance(question, answer):
    prompt = f"""
Question:
{question}

Answer:
{answer}

Score how relevant the answer is to the question from 1-10.

Return ONLY the score.
"""

    response = llm.invoke(prompt)

    return response.content.strip()