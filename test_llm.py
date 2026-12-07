
from app.tools.web_search import search_web
from app.llm.model import analyze_research

# Research question
query = "What are the latest developments in Agentic AI?"

# Step 1: Retrieve information
search_results = search_web(query, max_results=3)

# Step 2: Analyze information using Groq
analysis = analyze_research(query, search_results)

# Step 3: Display analysis
print("\n========== RESEARCH ANALYSIS ==========\n")
print(analysis)
