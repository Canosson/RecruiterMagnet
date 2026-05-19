from langchain_tavily import TavilySearch


tavily = TavilySearch(max_results=3)

def search_web(query: str) -> str:
    response = tavily.invoke(query)
    return "\n\n".join(r["content"] for r in response["results"])