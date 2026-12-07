import hashlib
from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.account import AccountModel
from app.models.transaction import TransactionModel
from app.schemas.transaction import TransactionCreate
from app.services import accounts


def create(
    db: Session,
    user_id: int,
    account_id: int,
    data: TransactionCreate,
) -> TransactionModel | None:
    if accounts.get(db, user_id, account_id) is None:
        return None

    dedupe_hash = hashlib.sha256(
        f"{data.booked_date}|{data.amount_paise}|{data.description_raw}".encode()
    ).hexdigest()
    transaction = TransactionModel(
        account_id=account_id,
        booked_date=data.booked_date,
        amount_paise=data.amount_paise,
        description_raw=data.description_raw,
        dedupe_hash=dedupe_hash,
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


def get(
    db: Session,
    user_id: int,
    transaction_id: int,
) -> TransactionModel | None:
    stmt = (
        select(TransactionModel)
        .join(AccountModel, TransactionModel.account_id == AccountModel.id)
        .where(
            TransactionModel.id == transaction_id,
            AccountModel.user_id == user_id,
        )
    )
    return db.scalar(stmt)


def list_for_user(
    db: Session,
    user_id: int,
    date_from: date | None,
    date_to: date | None,
    category_id: int | None,
    limit: int,
    offset: int,
) -> list[TransactionModel]:
    stmt = (
        select(TransactionModel)
        .join(AccountModel, TransactionModel.account_id == AccountModel.id)
        .where(AccountModel.user_id == user_id)
    )
    if date_from:
        stmt = stmt.where(TransactionModel.booked_date >= date_from)
    if date_to:
        stmt = stmt.where(TransactionModel.booked_date <= date_to)
    if category_id:
        stmt = stmt.where(TransactionModel.category_id == category_id)
    stmt = stmt.order_by(
        TransactionModel.booked_date.desc(),
        TransactionModel.id.desc(),
    )
    stmt = stmt.limit(limit).offset(offset)
    return list(db.scalars(stmt).all())


def set_category(
    db: Session,
    user_id: int,
    transaction_id: int,
    category_id: int | None,
) -> TransactionModel | None:
    transaction = get(db, user_id, transaction_id)
    if transaction is None:
        return None

    transaction.category_id = category_id
    transaction.category_source = "user"
    db.commit()
    db.refresh(transaction)
    return transaction
