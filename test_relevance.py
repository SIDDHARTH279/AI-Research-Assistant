
from app.llm.relevance_checker import check_source_relevance


# Test 1: Relevant sources
query = "What is Retrieval Augmented Generation (RAG)?"

relevant_sources = [
    {
        "title": "Introduction to Retrieval Augmented Generation",
        "content": (
            "RAG combines information retrieval with large "
            "language models. It retrieves relevant documents "
            "and provides them as context to an LLM."
        )
    },
    {
        "title": "How Vector Databases Work in RAG",
        "content": (
            "Vector databases store embeddings and retrieve "
            "semantically similar documents for RAG pipelines."
        )
    }
]

# Test 2: Irrelevant sources
irrelevant_sources = [
    {
        "title": "History of Classical Music",
        "content": (
            "Classical music developed over several centuries "
            "with composers such as Mozart and Beethoven."
        )
    },
    {
        "title": "Introduction to Cricket",
        "content": (
            "Cricket is a bat-and-ball sport played between "
            "two teams of eleven players."
        )
    }
]


print("\n--- TEST 1: RELEVANT SOURCES ---")

result_1 = check_source_relevance(
    query=query,
    search_results=relevant_sources
)

print(result_1)


print("\n--- TEST 2: IRRELEVANT SOURCES ---")

result_2 = check_source_relevance(
    query=query,
    search_results=irrelevant_sources
)

print(result_2)
