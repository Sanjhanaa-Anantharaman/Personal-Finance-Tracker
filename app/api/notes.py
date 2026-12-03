from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.base import get_db
from app.schemas import NoteCreate, NoteUpdate, Note
from app.services import notes as notes_service

router = APIRouter(prefix="/notes", tags=["notes"])


@router.post("", status_code=201, response_model=Note)
def create_note(data: NoteCreate, db: Session = Depends(get_db)):
    return notes_service.create(db, data)


@router.get("", response_model=list[Note])
def list_notes(db: Session = Depends(get_db)):
    return notes_service.list_all(db)


@router.get("/{note_id}", response_model=Note)
def get_note(note_id: int, db: Session = Depends(get_db)):
    note = notes_service.get(db, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.put("/{note_id}", response_model=Note)
def update_note(note_id: int, data: NoteUpdate, db: Session = Depends(get_db)):
    note = notes_service.update(db, note_id, data)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.delete("/{note_id}", status_code=204)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    success = notes_service.delete(db, note_id)
    if not success:
        raise HTTPException(status_code=404, detail="Note not found")
    return None
