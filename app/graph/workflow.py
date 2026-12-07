
from langgraph.graph import StateGraph, START, END

from app.graph.state import ResearchState
from app.graph.nodes import (
    query_validation_node,
    route_after_validation,
    invalid_query_node,
    research_node,
    relevance_check_node,
    route_after_relevance_check,
    insufficient_sources_node,
    analysis_node,
    report_node
)

def build_research_graph():

    graph_builder = StateGraph(ResearchState)

    # register node

    graph_builder.add_node('research', research_node)
    graph_builder.add_node('analysis', analysis_node)
    graph_builder.add_node("report", report_node)
    graph_builder.add_node("validate_query", query_validation_node)
    graph_builder.add_node("invalid_query", invalid_query_node)
    graph_builder.add_node("relevance_check", relevance_check_node)
    graph_builder.add_node("insufficient_sources", insufficient_sources_node)

    # define execution order
    graph_builder.add_edge(START, 'validate_query')
    graph_builder.add_conditional_edges(
        'validate_query',
        route_after_validation,
        {
            'research': 'research',
            'invalid_query': 'invalid_query'
        }
    )

    graph_builder.add_edge("invalid_query", END)

    graph_builder.add_edge("research", "relevance_check")

    graph_builder.add_conditional_edges(
        "relevance_check",
        route_after_relevance_check,
        {
            "analysis": "analysis",
            "insufficient_sources": "insufficient_sources"
        }
    )

    graph_builder.add_edge("insufficient_sources", END)
    graph_builder.add_edge("analysis", "report")
    graph_builder.add_edge("report", END)

    # compile graph
    research_graph = graph_builder.compile()

    return research_graph