from langchain_core.messages import AIMessage
from tools.mcp_tools import comparative_analysis_tool, trend_analysis_tool, causal_reasoning_tool, statistical_analysis_tool

class DeepAnalysisAgent:
    def __init__(self, llm):
        self.llm = llm

    def execute(self, state):
        web_results = state.get("web_results", {})
        comparative = comparative_analysis_tool.invoke({"documents": str(web_results)})
        trends = trend_analysis_tool.invoke({"data": str(web_results)})
        causal = causal_reasoning_tool.invoke({"events": str(web_results)})
        stats = statistical_analysis_tool.invoke({"data": str(web_results)})

        state["analysis_results"] = {
            "comparative": comparative,
            "trends": trends,
            "causal": causal,
            "statistics": stats
        }
        state["messages"].append(AIMessage(content="Completed deep analysis."))
        return state
