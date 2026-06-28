from datetime import datetime
from typing import List

from pydantic import BaseModel, Field


class Pack(BaseModel):
    quantity: int
    unit: str
    sales_unit: str

class Medicine(BaseModel):
    medicine_code: str

    brand_name: str
    generic_name: str

    manufacturer: str

    strength: str
    dosage_form: str
    pack: Pack

    category: str

    schedule_type: str

    mrp: float
    selling_price: float
    gst: float

    aliases: List[str] = []
    search_terms: List[str] = []
    search_text: str = ""

    is_active: bool = True

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)