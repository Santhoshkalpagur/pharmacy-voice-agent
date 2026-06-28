from dataclasses import dataclass, field


@dataclass
class OrderItem:

    medicine_code: str

    medicine_name: str

    quantity: int

    sales_unit: str

    price: float


@dataclass
class AgentSession:

    shop_id: str

    phone_number: str

    order_items: list[OrderItem] = field(default_factory=list)

    current_state: str = "COLLECTING_ORDER"

    pending_clarification: dict | None = None