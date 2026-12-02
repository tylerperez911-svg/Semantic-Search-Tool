from search import search


TEST_QUERIES = [
    {
        "query": "What is a REST API?",
        "relevant_sources": [
            "document1.txt"
        ]
    },
    {
        "query": "How does Python handle lists?",
        "relevant_sources": [
            "document2.md"
        ]
    },
    {
        "query": "What is a database?",
        "relevant_sources": [
            "document3.txt"
        ]
    },
    {
        "query": "What are embeddings?",
        "relevant_sources": [
            "document4.md"
        ]
    },
    {
        "query": "How does machine learning work?",
        "relevant_sources": [
            "document5.txt"
        ]
    }
]


def precision_at_k(results, relevant_sources, k):
    """Calculate precision at K based on source relevance."""
    top_results = results[:k]

    if not top_results:
        return 0.0

    relevant_count = sum(
        1
        for result in top_results
        if result["source"] in relevant_sources
    )

    return relevant_count / len(top_results)


def recall_at_k(results, relevant_sources, k):
    """Calculate recall at K based on relevant source matches."""
    top_results = results[:k]

    if not relevant_sources:
        return 0.0

    found_sources = {
        result["source"]
        for result in top_results
        if result["source"] in relevant_sources
    }

    return len(found_sources) / len(relevant_sources)


def evaluate_query(query, relevant_sources, k=3):
    """Evaluate one query using precision and recall."""
    results = search(
        query=query,
        n_results=k
    )

    precision = precision_at_k(
        results,
        relevant_sources,
        k
    )

    recall = recall_at_k(
        results,
        relevant_sources,
        k
    )

    return {
        "query": query,
        "precision": precision,
        "recall": recall,
        "results": results
    }


def run_evaluation():
    """Run the evaluation suite."""
    evaluations = []

    for test in TEST_QUERIES:
        result = evaluate_query(
            test["query"],
            test["relevant_sources"]
        )

        evaluations.append(result)

    return evaluations


if __name__ == "__main__":
    results = run_evaluation()

    for result in results:
        print(
            f"\nQuery: {result['query']}"
        )

        print(
            f"Precision: {result['precision']:.2f}"
        )

        print(
            f"Recall: {result['recall']:.2f}"
        )

        for item in result["results"]:
            print(
                f"- {item['source']} "
                f"(similarity: "
                f"{item['similarity']:.3f})"
            )