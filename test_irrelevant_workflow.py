
from unittest.mock import patch

from app.graph.workflow import build_research_graph


# Build graph
research_graph = build_research_graph()


# Fake irrelevant Tavily results
mock_search_results = [
    {
        "title": "History of Classical Music",
        "url": "https://example.com/classical-music",
        "content": (
            "Classical music developed over several centuries. "
            "Mozart and Beethoven were influential composers."
        ),
        "score": 0.95
    },
    {
        "title": "Introduction to Cricket",
        "url": "https://example.com/cricket",
        "content": (
            "Cricket is a bat-and-ball sport played between "
            "two teams of eleven players."
        ),
        "score": 0.92
    }
]


# Initial state
initial_state = {
    "query": "What is Retrieval Augmented Generation (RAG)?",
    "is_valid_query": False,
    "validation_message": "",
    "search_results": [],
    "is_relevant": False,
    "relevance_message": "",
    "analysis": "",
    "report": ""
}


# Mock search_web so no actual Tavily API call happens
with patch(
    "app.graph.nodes.search_web",
    return_value=mock_search_results
) as mocked_search:

    result = research_graph.invoke(initial_state)

    # Verify search was called
    mocked_search.assert_called_once()


# Display results
print("\n========== RELEVANCE TEST ==========")

print("Query:", initial_state["query"])

print("Sources retrieved:", len(result["search_results"]))

print("Is relevant:", result["is_relevant"])

print("Relevance message:", result["relevance_message"])

print("\n========== FINAL REPORT ==========")

print(result["report"])
