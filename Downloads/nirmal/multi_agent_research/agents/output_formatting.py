from langchain_core.messages import AIMessage
from datetime import datetime
from tools.mcp_tools import report_structuring_tool, citation_formatter, visualization_generator, executive_summary_generator

class OutputFormattingAgent:
    def __init__(self, llm):
        self.llm = llm

    def execute(self, state):
        analysis = state.get("analysis_results", {})
        structure = report_structuring_tool.invoke({"content": str(analysis)})
        citations = citation_formatter.invoke({"sources": str(state.get("web_results", {}))})
        visualizations = visualization_generator.invoke({"data": str(analysis)})
        exec_summary = executive_summary_generator.invoke({"report": str(analysis)})

        state["formatted_output"] = {
            "structure": structure,
            "citations": citations,
            "visualizations": visualizations,
            "executive_summary": exec_summary
        }
        state["final_report"] = self._generate_final_report(state)
        state["messages"].append(AIMessage(content="Final report generated."))
        return state

    def _generate_final_report(self, state):
        query = state["query"]
        analysis = state.get("analysis_results", {})
        validation = state.get("validation_results", {})
        formatted = state.get("formatted_output", {})

        report = f"""
{'='*80}
RESEARCH REPORT
{'='*80}

RESEARCH QUERY: {query}
DATE: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

EXECUTIVE SUMMARY:
{formatted.get('executive_summary', {}).get('summary', 'Summary not available')}

KEY FINDINGS:
- Comparative Analysis: {analysis.get('comparative', {}).get('correlation_score', 'N/A')}
- Trend Analysis: {analysis.get('trends', {}).get('forecast', 'N/A')}
- Overall Confidence: {validation.get('confidence', {}).get('overall_confidence', 'N/A')}

CITATIONS:
{chr(10).join(formatted.get('citations', {}).get('formatted_citations', ['No citations available']))}

END OF REPORT
{'='*80}
        """
        return report
