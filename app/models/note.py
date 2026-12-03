from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base


class NoteModel(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(nullable=False)
    content: Mapped[str]
