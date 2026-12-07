from app.graph.state import ResearchState
from app.tools.web_search import search_web
from app.llm.model import analyze_research
from app.llm.report_generator import generate_research_report 
from app.llm.query_validator import validate_query
from app.llm.relevance_checker import check_source_relevance



def route_after_relevance_check(state: ResearchState) -> str:

    if state["is_relevant"]:
        return "analysis"

    return "insufficient_sources"


def insufficient_sources_node(state: ResearchState) -> dict:
    """
    Generate a response when retrieved sources are irrelevant.
    """

    return {
        "report": (
            "## Insufficient Relevant Sources\n\n"
            f"{state['relevance_message']}\n\n"
            "We couldn't find sufficiently relevant information "
            "to generate a reliable research report. "
            "Please try refining your research query."
        )
    }


def relevance_check_node(state: ResearchState) -> dict:
    '''
    check whether retrieved sources are relevant to the query.
    '''

    result = check_source_relevance(
        query= state['query'],
        search_results=state['search_results']
    )

    return {
        'is_relevant': result['is_relevant'],
        'relevance_message': result['reason']
    }

def route_after_validation(state: ResearchState) -> str:

    if state["is_valid_query"]:
        return "research"

    return "invalid_query"

def invalid_query_node(state: ResearchState) -> dict:

    return {
        'report': (
            "## Invalid Research Query\n\n"
            f"{state['validation_message']}\n\n"
            "Please enter a clear research topic or question."
        )
    }

def query_validation_node(state: ResearchState) -> dict:
    '''
    Validate the user's research query
    '''

    query = state['query']

    validation_result = validate_query(query)

    return {
        'is_valid_query': validation_result['is_valid'],
        'validation_message': validation_result['reason']
    }


def research_node(state:ResearchState):
    """
    Retrieve information from the internet.
    """

    query = state['query']

    search_results = search_web(
        query=query,
        max_results=5
    )

    return {
        'search_results': search_results
    }



def analysis_node(state: ResearchState) -> dict:
    """
    Analyze retrieved information using an LLM.
    """

    query = state["query"]
    search_results = state["search_results"]

    analysis = analyze_research(
        query=query,
        search_results=search_results
    )

    return {
        "analysis": analysis
    }


def report_node(state: ResearchState) -> dict:

    """
    Generate a structured research report.
    """

    report = generate_research_report(
        query=state["query"],
        analysis=state["analysis"],
        search_results=state["search_results"]
    )

    return {
        "report": report
    }


    