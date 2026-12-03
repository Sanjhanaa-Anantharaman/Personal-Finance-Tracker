from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.note import NoteModel
from app.schemas import NoteCreate, NoteUpdate


def create(db: Session, data: NoteCreate):
    note = NoteModel(title=data.title, content=data.content)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


def list_all(db):
    return list(db.scalars(select(NoteModel)).all())


def get(db, note_id):
    return db.get(NoteModel, note_id)


def update(db, note_id, data: NoteUpdate):
    note = db.get(NoteModel, note_id)
    if not note:
        return None
    note.title = data.title
    note.content = data.content
    db.commit()
    db.refresh(note)
    return note


def delete(db, note_id):
    note = db.get(NoteModel, note_id)
    if not note:
        return False
    db.delete(note)
    db.commit()
    return True
