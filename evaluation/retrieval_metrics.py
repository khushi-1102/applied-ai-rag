from typing import List


def hit_rate(retrieved: List[str], relevant: List[str]):
    return int(any(doc in relevant for doc in retrieved))


def recall_at_k(retrieved: List[str], relevant: List[str]):
    if not relevant:
        return 0.0

    hits = len(set(retrieved) & set(relevant))
    return hits / len(relevant)


def mrr(retrieved: List[str], relevant: List[str]):
    for i, doc in enumerate(retrieved):
        if doc in relevant:
            return 1 / (i + 1)
    return 0.0


def ndcg_at_k(retrieved: List[str], relevant: List[str]):
    import math

    dcg = 0

    for i, doc in enumerate(retrieved):
        if doc in relevant:
            dcg += 1 / math.log2(i + 2)

    ideal = min(len(relevant), len(retrieved))

    idcg = sum(
        1 / math.log2(i + 2)
        for i in range(ideal)
    )

    if idcg == 0:
        return 0.0

    return dcg / idcg