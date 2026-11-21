from sqlmodel import SQLModel, Field, Relationship
from typing import Optional

class User(SQLModel, table= True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    email: str = Field(unique=True)
    college: str

    #Relationship - one to many: One user can have multiple books 
    books: list["Book"] = Relationship(back_populates="owner")


class UserCreate(SQLModel):
    name: str = Field(index=True)
    email: str = Field(unique=True)
    college: str


class UserRead(SQLModel):
    id: int
    name: str
    email: str
    college: str

#avoid circular import
from models.book import Book
User.model_rebuild()