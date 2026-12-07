import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

api_key = os.getenv('TAVILY_API_KEY')

if not api_key:
    raise ValueError("TAVILY_API_KEY not found")

tavily_client = TavilyClient(api_key=api_key)


def search_web(query: str, max_results: int = 5):
    """
    Search the web using Tavily.

    Args:
        query: Research topic.
        max_results: Maximum number of results.

    Returns:
        List of search results.
    """

    response = tavily_client.search(
        query=query,
        max_results=max_results,
        search_depth='basic'
    )

    results = response.get('results', [])
    return [
        {
            "title": result.get("title"),
            "url": result.get("url"),
            "content": result.get("content"),
            "score": result.get("score")
        }
        for result in results
    ]