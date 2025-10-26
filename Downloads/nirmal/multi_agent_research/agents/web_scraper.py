from langchain_core.messages import AIMessage
from tools.mcp_tools import web_search_tool, semantic_search_tool, keyword_search_tool

class WebScraperAgent:
    def __init__(self, llm):
        self.llm = llm

    def execute(self, state):
        web_results = web_search_tool.invoke({"query": state["query"]})
        semantic_results = semantic_search_tool.invoke({"query": state["query"], "documents": str(web_results)})
        keyword_results = keyword_search_tool.invoke({"keywords": state["query"]})

        state["web_results"] = {
            "web_search": web_results,
            "semantic_search": semantic_results,
            "keyword_search": keyword_results
        }
        state["messages"].append(AIMessage(content=f"Retrieved {web_results['count']} web sources."))
        return state
