from datetime import datetime
from pydantic import BaseModel, Field


class Inventory(BaseModel):
    medicine_code: str

    quantity: int

    purchase_price: float

    selling_price: float

    warehouse: str

    batch_number: str

    expiry_date: str

    created_at: datetime = Field(default_factory=datetime.utcnow)

    updated_at: datetime = Field(default_factory=datetime.utcnow)