from langgraph.graph import StateGraph, END
from state import AgentState
from nodes.generate import genearte_post
from nodes.critique import critique_post
from nodes.revise import revise_post

def should_continue(state: AgentState) -> str:
    critique = state["critique"]
    if critique.overall_score >= 7 or state["iterations"] >= 3: # type: ignore
        return "end"
    return "revise"


# Building graph:
builder = StateGraph(AgentState)

# building nodes:
builder.add_node("generate_post", genearte_post)
builder.add_node("critique_post", critique_post)
builder.add_node("revise_post", revise_post)

# building edges:
builder.set_entry_point("generate_post")
builder.add_edge("generate_post", "critique_post")
builder.add_conditional_edges("critique_post", should_continue, {"revise": "revise_post", "end": END})
builder.add_edge("revise_post", "critique_post")

graph = builder.compile()