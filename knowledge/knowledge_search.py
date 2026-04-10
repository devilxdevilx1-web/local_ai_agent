from knowledge.python_knowledge_base import PYTHON_KNOWLEDGE, KNOWLEDGE_BY_ID

def search_knowledge(query: str) -> list:
    """
    Search the knowledge base for topics matching the query.
    Returns a list of matching entries, best match first.
    """
    query_lower = query.lower()
    query_words = set(query_lower.split())

    results = []

    for item in PYTHON_KNOWLEDGE:
        score = 0

        # Exact topic match — highest score
        if query_lower in item["topic"].lower():
            score += 10

        # Alias match
        for alias in item.get("aliases", []):
            if alias in query_lower:
                score += 8

        # Individual word matches in topic
        for word in query_words:
            if len(word) > 3 and word in item["topic"].lower():
                score += 3

        # Word matches in explanation
        if score == 0:
            explanation = item.get("explanation", "").lower()
            for word in query_words:
                if len(word) > 3 and word in explanation:
                    score += 1

        if score > 0:
            results.append((score, item))

    # Sort by score descending
    results.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in results]


def get_topic_by_id(topic_id: str) -> dict | None:
    """Get a specific topic by its ID."""
    return KNOWLEDGE_BY_ID.get(topic_id)


def get_topics_by_category(category: str) -> list:
    """Get all topics in a category."""
    return [item for item in PYTHON_KNOWLEDGE if item["category"] == category]


def get_topics_by_difficulty(difficulty: str) -> list:
    """Get all topics at a given difficulty level."""
    return [item for item in PYTHON_KNOWLEDGE if item["difficulty"] == difficulty]


def list_all_topics() -> list:
    """Return a summary list of all topics."""
    return [{"id": item["id"], "topic": item["topic"],
             "category": item["category"], "difficulty": item["difficulty"]}
            for item in PYTHON_KNOWLEDGE]