from dataclasses import dataclass, field
from app.models.conversation import ConversationTurn


@dataclass
class OrderItem:

    medicine_code: str

    medicine_name: str

    quantity: int

    sales_unit: str

    price: float


@dataclass
class OrderSession:

    shop_id: str

    phone_number: str

    items: list[OrderItem] = field(default_factory=list)

    current_state: str = "COLLECTING"

    pending_action: dict | None = None

    pending_medicine = None

    last_referenced_medicine: str | None = None

    last_action: str | None = None

    history: list[ConversationTurn] = field(default_factory=list)