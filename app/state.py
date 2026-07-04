from typing import TypedDict


class EmailAgentState(TypedDict):
    service: object

    email: dict

    category: str

    reply: str