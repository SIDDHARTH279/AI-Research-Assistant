
from app.tools.web_search import search_web

query = "Latest developments in Agentic AI"

results = search_web(query, max_results=5)

for index, result in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Title:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"][:300])
    print("Score:", result["score"])
