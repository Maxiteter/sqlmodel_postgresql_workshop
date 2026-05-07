from typing import Optional

from sqlmodel import Field, Relationship, SQLModel


class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=100, index=True)
    description: Optional[str] = None


class Item(ItemBase, table=True):
    __tablename__ = "items"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", index=True)

    user: Optional["User"] = Relationship(back_populates="items")


class ItemCreate(ItemBase):
    user_id: int


class ItemRead(ItemBase):
    id: int
    user_id: int


from models.users import User  # noqa: E402
