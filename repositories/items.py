from sqlmodel import Session, select

from models.items import Item, ItemCreate


def create_item(session: Session, item_data: ItemCreate) -> Item:
    item = Item.model_validate(item_data)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


def get_item_by_id(session: Session, item_id: int) -> Item | None:
    return session.get(Item, item_id)


def get_items(session: Session) -> list[Item]:
    statement = select(Item)
    return list(session.exec(statement).all())


def get_items_by_user_id(session: Session, user_id: int) -> list[Item]:
    statement = select(Item).where(Item.user_id == user_id)
    return list(session.exec(statement).all())


def delete_item(session: Session, item: Item) -> None:
    session.delete(item)
    session.commit()
