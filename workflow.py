from typing import TypedDict, Union
from langgraph.graph import StateGraph, END

from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.executor import executor_agent
from agents.reviewer import reviewer_agent
from agents.visualizer import visualizer_agent
from agents.pdf_generator import pdf_agent


# Workflow State
class WorkflowState(TypedDict, total=False):
    task: str
    plan: Union[list[str], str]
    research: str
    execution: str
    review: str
    image_path: str
    visual_summary: str
    pdf_path: str
    pdf_summary: str


# Planner Agent
def planner_node(state: WorkflowState):
    print("Planner Agent is working...")

    result = planner_agent(state["task"])

    return {"plan": result}


# Researcher Agent
def researcher_node(state: WorkflowState):
    print("Researcher Agent is working...")

    result = researcher_agent(
        state["task"],
        state["plan"]
    )

    return {"research": result}


# Executor Agent
def executor_node(state: WorkflowState):
    print("Executor Agent is working...")

    result = executor_agent(
        state["task"],
        state["plan"],
        state["research"]
    )

    return {"execution": result}


# Reviewer Agent
def reviewer_node(state: WorkflowState):
    print("Reviewer Agent is reviewing...")

    result = reviewer_agent(
        state["task"],
        state["execution"]
    )

    return {"review": result}


# Visualizer Agent (5th Agent)
def visualizer_node(state: WorkflowState):
    print("Image Representation Agent is creating visual...")

    result = visualizer_agent(
        state["task"],
        state["plan"],
        state["research"],
        state["execution"],
        state["review"],
    )

    return {
        "image_path": result["image_path"],
        "visual_summary": result["visual_summary"],
    }


# PDF Report Agent (6th Agent)
def pdf_node(state: WorkflowState):
    print("PDF Report Agent is generating PDF...")

    result = pdf_agent(
        state["task"],
        state["plan"],
        state["research"],
        state["execution"],
        state["review"],
        state.get("image_path", ""),
        state.get("visual_summary", ""),
    )

    return {
        "pdf_path": result["pdf_path"],
        "pdf_summary": result["pdf_summary"],
    }


# Build Workflow
def build_workflow():

    graph = StateGraph(WorkflowState)

    graph.add_node("planner", planner_node)
    graph.add_node("researcher", researcher_node)
    graph.add_node("executor", executor_node)
    graph.add_node("reviewer", reviewer_node)
    graph.add_node("visualizer", visualizer_node)
    graph.add_node("pdf", pdf_node)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "researcher")
    graph.add_edge("researcher", "executor")
    graph.add_edge("executor", "reviewer")
    graph.add_edge("reviewer", "visualizer")
    graph.add_edge("visualizer", "pdf")
    graph.add_edge("pdf", END)

    return graph.compile()


# Run Workflow
def run_workflow(task):

    if not isinstance(task, str) or len(task.strip()) < 5:
        raise ValueError("Enter a valid task.")

    workflow = build_workflow()

    result = workflow.invoke({
        "task": task.strip()
    })

    return result


# Main Function
if __name__ == "__main__":

    print("====================================")
    print(" MULTI-AGENT TASK AUTOMATION SYSTEM")
    print("====================================")

    task = input("Enter your task: ")

    try:
        result = run_workflow(task)

        print("\n========== FINAL OUTPUT ==========")

        print("\nPLAN:")
        print(result["plan"])

        print("\nRESEARCH:")
        print(result["research"])

        print("\nEXECUTION:")
        print(result["execution"])

        print("\nREVIEW:")
        print(result["review"])

        print("\nIMAGE REPRESENTATION:")
        print(result["image_path"])

        print("\nPDF REPORT:")
        print(result["pdf_path"])

        print("\nTask completed successfully!")

    except Exception as e:
        print("Error:", e)