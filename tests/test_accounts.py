import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.models.user import UserModel
from app.schemas.account import AccountCreate
from app.services import accounts


@pytest.fixture
def db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    Base.metadata.drop_all(engine)
    engine.dispose()


def create_user(db: Session, email: str) -> UserModel:
    user = UserModel(email=email, password_hashed="hashed")
    db.add(user)
    db.commit()
    return user


def test_account_crud_is_scoped_to_owner(db: Session):
    owner = create_user(db, "owner@example.com")
    other_user = create_user(db, "other@example.com")

    account = accounts.create(
        db,
        owner.id,
        AccountCreate(name="Checking", bank_name="Example Bank"),
    )

    assert account.user_id == owner.id
    assert [item.id for item in accounts.list_for_user(db, owner.id)] == [account.id]
    assert accounts.list_for_user(db, other_user.id) == []
    assert accounts.get(db, other_user.id, account.id) is None
    assert accounts.delete(db, other_user.id, account.id) is None
    assert accounts.get(db, owner.id, account.id) is not None

    deleted = accounts.delete(db, owner.id, account.id)
    assert deleted is not None
    assert deleted.id == account.id
    assert accounts.get(db, owner.id, account.id) is None
