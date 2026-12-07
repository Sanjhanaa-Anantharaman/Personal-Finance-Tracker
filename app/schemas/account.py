from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AccountCreate(BaseModel):
    name: str
    bank_name: str


class AccountRead(BaseModel):
    id: int
    name: str
    bank_name: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
