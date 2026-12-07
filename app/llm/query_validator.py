
from app.llm.model import llm
from langchain_core.messages import SystemMessage, HumanMessage


def validate_query(query: str) -> dict:
    """
    Determine whether a user query is suitable for research.

    Returns:
        Dictionary containing validity and explanation.
    """

    system_prompt = """
    You are a research query validator.

    Your responsibility is to determine whether a user input
    represents a coherent research question or research topic.

    Return INVALID when:
    - The input is meaningless random characters.
    - The input contains only random numbers.
    - There is no identifiable research intent.
    - The input is unintelligible.

    Return VALID when:
    - The input asks a meaningful question.
    - The input identifies a recognizable research topic.
    - The input asks about a niche, unusual or unfamiliar subject.
    - The input asks about slang, internet culture or unusual
      expressions with an identifiable research purpose.

    Do not reject a query simply because it is unusual.

    Return ONLY valid JSON in this format:

    {
        "status": "VALID",
        "reason": "Brief explanation"
    }

    Or:

    {
        "status": "INVALID",
        "reason": "Brief explanation"
    }
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=f"User query: {query}")
    ])

    import json

    try:
        result = json.loads(response.content)

        status = result.get("status", "").upper()

        if status not in ["VALID", "INVALID"]:
            raise ValueError("Unexpected validation status")

        return {
            "is_valid": status == "VALID",
            "reason": result.get("reason", "")
        }

    except (json.JSONDecodeError, ValueError):
        raise ValueError(
            "LLM returned an invalid query validation response"
        )
