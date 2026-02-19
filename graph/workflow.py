from langgraph.graph import StateGraph, END
from graph.state import ChatState

from agents.greeter import greeter_agent
from agents.retention import retention_agent
from agents.processor import processor_agent


def route_intent(state: ChatState):

    intent = state["intent"]

    if intent in ["financial_hardship", "service_value", "overheating"]:
        return "retention"

    elif intent in ["technical_support", "battery_issues", "billing"]:
        return "processor"

    elif intent == "confirmed_cancellation":
        return "processor"

    return "retention"


def build_workflow():

    workflow = StateGraph(ChatState)

    workflow.add_node("greeter", greeter_agent)
    workflow.add_node("retention", retention_agent)
    workflow.add_node("processor", processor_agent)

    workflow.set_entry_point("greeter")

    workflow.add_conditional_edges(
        "greeter",
        route_intent,
        {
            "retention": "retention",
            "processor": "processor"
        }
    )

    # VERY IMPORTANT
    workflow.add_edge("retention", END)
    workflow.add_edge("processor", END)

    app = workflow.compile()

    return app