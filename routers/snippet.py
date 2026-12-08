from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.database import SessionLocal
from models.snippet import Snippet
from schemas.snippet import SnippetCreate, SnippetResponse

router = APIRouter(
    prefix="/snippets",
    tags=["Snippets"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=SnippetResponse)
def create_snippet(data: SnippetCreate, db: Session = Depends(get_db)):
    new_snippet = Snippet(**data.model_dump())

    db.add(new_snippet)
    db.commit()
    db.refresh(new_snippet)

    return new_snippet


@router.get("/", response_model=list[SnippetResponse])
def get_snippets(db: Session = Depends(get_db)):
    return db.query(Snippet).all()


@router.get("/{snippet_id}", response_model=SnippetResponse)
def get_snippet(snippet_id: int, db: Session = Depends(get_db)):
    snippet = db.query(Snippet).filter(Snippet.id == snippet_id).first()

    if snippet is None:
        raise HTTPException(status_code=404, detail="Snippet not found")

    return snippet


@router.delete("/{snippet_id}")
def delete_snippet(snippet_id: int, db: Session = Depends(get_db)):
    snippet = db.query(Snippet).filter(Snippet.id == snippet_id).first()

    if snippet is None:
        raise HTTPException(status_code=404, detail="Snippet not found")

    db.delete(snippet)
    db.commit()

    return {"message": "Snippet deleted successfully"}