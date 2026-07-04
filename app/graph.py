from langgraph.graph import StateGraph, END

from state import EmailAgentState

from nodes import (
    read_email_node,
    classify_email_node,
    generate_reply_node,
    create_draft_node,
    should_reply,
)

builder = StateGraph(EmailAgentState)

builder.add_node("read_email", read_email_node)

builder.add_node("classify", classify_email_node)

builder.add_node("reply", generate_reply_node)

builder.add_node("draft", create_draft_node)

builder.set_entry_point("read_email")

builder.add_edge(
    "read_email",
    "classify"
)

builder.add_conditional_edges(
    "classify",
    should_reply,
    {
        "reply": "reply",
        "ignore": END,
    },
)

builder.add_edge(
    "reply",
    "draft"
)

builder.add_edge(
    "draft",
    END
)

email_graph = builder.compile()