import os
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolExecutor

# Import agents
from agents.research_coordinator import ResearchCoordinatorAgent
from agents.web_scraper import WebScraperAgent
from agents.deep_analysis import DeepAnalysisAgent
from agents.fact_checking import FactCheckingAgent
from agents.output_formatting import OutputFormattingAgent

def create_research_workflow(query: str):
    llm = ChatOpenAI(model="gpt-4", temperature=0.7, api_key=os.getenv("OPENAI_API_KEY"))

    coordinator = ResearchCoordinatorAgent(llm)
    scraper = WebScraperAgent(llm)
    analyzer = DeepAnalysisAgent(llm)
    validator = FactCheckingAgent(llm)
    formatter = OutputFormattingAgent(llm)

    state = {
        "query": query,
        "subtasks": [],
        "web_results": {},
        "analysis_results": {},
        "validation_results": {},
        "formatted_output": {},
        "messages": [],
        "final_report": ""
    }

    graph = StateGraph()
    graph.add_state("coordinator", lambda s: coordinator.execute(s))
    graph.add_state("scraper", lambda s: scraper.execute(s))
    graph.add_state("analyzer", lambda s: analyzer.execute(s))
    graph.add_state("validator", lambda s: validator.execute(s))
    graph.add_state("formatter", lambda s: formatter.execute(s))
    graph.add_state("end", lambda s: END)

    graph.add_transition("coordinator", "scraper")
    graph.add_transition("scraper", "analyzer")
    graph.add_transition("analyzer", "validator")
    graph.add_transition("validator", "formatter")
    graph.add_transition("formatter", "end")

    executor = ToolExecutor(graph)
    final_state = executor.run(state, start_state="coordinator")

    print(final_state.get("final_report", "No report generated"))
    return final_state


if __name__ == "__main__":
    create_research_workflow("Impact of AI on Renewable Energy")
