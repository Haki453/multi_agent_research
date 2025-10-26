from langchain_core.messages import AIMessage
from tools.mcp_tools import source_credibility_checker, cross_reference_validator, confidence_scorer, contradiction_detector

class FactCheckingAgent:
    def __init__(self, llm):
        self.llm = llm

    def execute(self, state):
        web_results = state.get("web_results", {})
        analysis = state.get("analysis_results", {})

        credibility = source_credibility_checker.invoke({"source": str(web_results)})
        validation = cross_reference_validator.invoke({"claim": str(analysis)})
        confidence = confidence_scorer.invoke({"findings": str(analysis)})
        contradictions = contradiction_detector.invoke({"statements": str(analysis)})

        state["validation_results"] = {
            "credibility": credibility,
            "validation": validation,
            "confidence": confidence,
            "contradictions": contradictions
        }
        state["messages"].append(AIMessage(content=f"Validation complete. Overall confidence: {confidence['overall_confidence']}"))
        return state
