from pydantic import BaseModel,Field
from datetime import datetime
from typing import Optional

class Address(BaseModel):
    door_no:str
    street:str
    city:str
    state:str
    pincode:str

class ContactPerson(BaseModel):
    name: str
    mobile: str

class BusinessDetails(BaseModel):
    gstin:str
    drug_license: str
    credit_limit: float 
    payment_terms_days:int

class Shop(BaseModel):
    shop_id: str
    shop_name: str
    owner_name: str
    phone: str
    email: Optional[str] = None

    address: Address
    contact_person: ContactPerson
    business: BusinessDetails

    preferred_language:str="English"
    status: str ="Active"

    created_at:datetime = Field(default_factory=datetime.utcnow)
    updated_at:datetime = Field(default_factory=datetime.utcnow)


