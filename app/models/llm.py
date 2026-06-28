from typing import Literal
from pydantic import BaseModel


class Action(BaseModel):
    action: Literal[
        "ADD_ITEM",
        "REMOVE_ITEM",
        "UPDATE_QUANTITY",
        "CONFIRM_ORDER",
        "GET_SUMMARY",
        "CHECK_AVAILABILITY",
        "SELECT_MEDICINE",
        "UNKNOWN"
    ]

    medicine: str | None = None

    quantity: int | None = None

    sales_unit: str | None = None


class LLMResponse(BaseModel):
    actions: list[Action]