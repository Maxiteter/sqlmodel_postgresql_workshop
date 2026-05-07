from typing import Optional

from sqlmodel import Field, Relationship, SQLModel


class UserBase(SQLModel):
    username: str = Field(min_length=1, max_length=100, index=True)
    email: str = Field(min_length=5, max_length=255, index=True)


class User(UserBase, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)

    items: list["Item"] = Relationship(back_populates="user")


class UserCreate(UserBase):
    pass


class UserRead(UserBase):
    id: int


from models.items import Item  # noqa: E402
