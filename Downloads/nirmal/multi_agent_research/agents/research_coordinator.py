from langchain_core.messages import AIMessage
from tools.mcp_tools import query_decomposition, task_prioritization, progress_tracking, result_synthesis

class ResearchCoordinatorAgent:
    def __init__(self, llm):
        self.llm = llm

    def execute(self, state):
        decomposition = query_decomposition.invoke({"query": state["query"]})
        state["subtasks"] = decomposition["subtasks"]
        task_prioritization.invoke({"tasks": str(decomposition)})
        progress_tracking.invoke({"agent_statuses": "initializing"})
        state["messages"].append(AIMessage(content=f"Decomposed query into {len(state['subtasks'])} subtasks."))
        return state

