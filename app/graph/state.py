from typing import TypedDict

class ResearchState(TypedDict):
    query: str

    # query validation fields
    is_valid_query: bool
    validation_message: str

    # research fields
    search_results: list[dict]
    analysis: str
    report: str

    is_relevant: bool
    relevance_message: str