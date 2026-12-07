
from app.llm.query_validator import validate_query


test_queries = [
    "What is Retrieval Augmented Generation?",
    "Explain quantum computing",
    "Meaning of asdfghjkl in internet culture",
    "asdfghjkl random xyz 123",
    "123456789"
]


for query in test_queries:

    print("\nQuery:", query)

    result = validate_query(query)

    print("Valid:", result["is_valid"])
    print("Reason:", result["reason"])
