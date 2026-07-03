def cost_comparison():
    return [
        {
            "vectors": "100K",
            "Managed DB ($/month)": 20,
            "ChromaDB ($/month)": 0,
            "Savings (%)": 100
        },
        {
            "vectors": "1M",
            "Managed DB ($/month)": 100,
            "ChromaDB ($/month)": 0,
            "Savings (%)": 100
        },
        {
            "vectors": "10M",
            "Managed DB ($/month)": 800,
            "ChromaDB ($/month)": 0,
            "Savings (%)": 100
        }
    ]


if __name__ == "__main__":
    from pprint import pprint

    pprint(cost_comparison())