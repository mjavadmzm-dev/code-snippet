from fastapi import FastAPI

from database.database import Base, engine
from routers.snippet import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CodeSnippet API",
    description="A simple code snippet management system",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Welcome to CodeSnippet API"}