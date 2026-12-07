from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class TransactionCreate(BaseModel):
    booked_date: date
    amount_paise: int
    description_raw: str


class TransactionRead(BaseModel):
    id: int
    account_id: int
    booked_date: date
    amount_paise: int
    description_raw: str
    merchant_clean: str | None
    category_id: int | None
    category_source: str | None
    balance_paise: int | None
    dedupe_hash: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TransactionCategoryUpdate(BaseModel):
    category_id: int | None
