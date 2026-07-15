from typing import List, Dict, TypedDict
from langgraph.graph import StateGraph, END

from memory.memory_store import init_memory
from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.writer import writer_agent
from agents.reflector import reflector_agent
from reports.report_writer import save_final_report

class ResearchState(TypedDict):
    topic: str
    memory: List[Dict]
    plan: List[str]
    findings: List[Dict]
    draft_report: str
    reflection_notes: str
    final_report: str
    output_path: str

def build_research_graph():
    graph = StateGraph(ResearchState)

    graph.add_node("planner", planner_agent)
    graph.add_node("executor", executor_agent)
    graph.add_node("writer", writer_agent)
    graph.add_node("reflector", reflector_agent)
    graph.add_node("save_report", save_final_report)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "executor")
    graph.add_edge("executor", "writer")
    graph.add_edge("writer", "reflector")
    graph.add_edge("reflector", "save_report")
    graph.add_edge("save_report", END)

    return graph.compile()

def run_research_agent(topic: str):
    init_memory()

    app = build_research_graph()

    initial_state: ResearchState = {
        "topic": topic,
        "memory": [],
        "plan": [],
        "findings": [],
        "draft_report": "",
        "reflection_notes": "",
        "final_report": "",
        "output_path": "",
    }

    return app.invoke(initial_state)

