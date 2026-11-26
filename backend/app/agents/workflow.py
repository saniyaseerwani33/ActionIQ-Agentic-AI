def run_agent_workflow(subject, body, analyzer):
    # LangGraph stateful workflow when available; deterministic fallback otherwise.
    def analyze_node(state):
        return {"analysis": analyzer(state["subject"], state["body"]),
                "steps": state.get("steps", []) + ["Analyze email", "Extract actionable items"]}
    state = {"subject":subject, "body":body, "analysis":None, "steps":[]}
    try:
        from langgraph.graph import StateGraph, END
        from typing import TypedDict, Any
        class AgentState(TypedDict):
            subject: str
            body: str
            analysis: Any
            steps: list
        graph = StateGraph(AgentState)
        graph.add_node("analyze", analyze_node)
        graph.set_entry_point("analyze")
        graph.add_edge("analyze", END)
        result = graph.compile().invoke(state)
        return result["analysis"], result["steps"], "LangGraph"
    except Exception:
        result = analyze_node(state)
        return result["analysis"], result["steps"], "Fallback workflow"
