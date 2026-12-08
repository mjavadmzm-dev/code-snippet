from sqlalchemy import Column, Integer, String, Text
from database.database import Base


class Snippet(Base):
    __tablename__ = "snippets"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    code = Column(Text, nullable=False)
    language = Column(String, nullable=False)
    category = Column(String, nullable=False)