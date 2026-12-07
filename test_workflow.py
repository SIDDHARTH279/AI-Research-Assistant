
from app.graph.workflow import build_research_graph
from app.graph.workflow import build_research_graph

research_graph = build_research_graph()

print(
    research_graph.get_graph().draw_mermaid()
)

# Build graph
research_graph = build_research_graph()

topic = "What is Retrieval Augmented Generation?"

# Initial state
initial_state = {
    "query": topic,
    "is_valid_query": False,
    "validation_message": "",
    "search_results": [],
    "is_relevant": False,
    "relevance_message": "",
    "analysis": "",
    "report": ""
}


# Execute workflow
result = research_graph.invoke(initial_state)


# Display final report
print("\n========== FINAL RESEARCH REPORT ==========\n")

print(result["report"])
