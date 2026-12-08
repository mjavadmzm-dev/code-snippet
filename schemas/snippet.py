from pydantic import BaseModel


class SnippetCreate(BaseModel):
    title: str
    description: str
    code: str
    language: str
    category: str


class SnippetResponse(SnippetCreate):
    id: int

    class Config:
        from_attributes = True