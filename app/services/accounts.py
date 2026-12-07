from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.account import AccountModel
from app.schemas.account import AccountCreate


def create(db: Session, user_id: int, data: AccountCreate) -> AccountModel:
    account = AccountModel(user_id=user_id, **data.model_dump())
    db.add(account)
    db.commit()
    db.refresh(account)
    return account


def list_for_user(db: Session, user_id: int) -> list[AccountModel]:
    statement = select(AccountModel).where(AccountModel.user_id == user_id)
    return list(db.scalars(statement).all())


def get(db: Session, user_id: int, account_id: int) -> AccountModel | None:
    stmt = select(AccountModel).where(
        AccountModel.id == account_id,
        AccountModel.user_id == user_id,
    )
    return db.scalar(stmt)


def delete(db: Session, user_id: int, account_id: int) -> AccountModel | None:
    account = get(db, user_id, account_id)
    if account is None:
        return None

    db.delete(account)
    db.commit()
    return account
