from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from database import get_session
from models.items import ItemCreate, ItemRead
from repositories.items import (
    create_item,
    delete_item,
    get_item_by_id,
    get_items,
    get_items_by_user_id,
)
from repositories.users import get_user_by_id


router = APIRouter(prefix="/items", tags=["Items"])


@router.post("/", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_new_item(
    item_data: ItemCreate,
    session: Session = Depends(get_session),
) -> ItemRead:
    user = get_user_by_id(session, item_data.user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return create_item(session, item_data)


@router.get("/", response_model=list[ItemRead])
def read_items(session: Session = Depends(get_session)) -> list[ItemRead]:
    return get_items(session)


@router.get("/{item_id}", response_model=ItemRead)
def read_item(
    item_id: int,
    session: Session = Depends(get_session),
) -> ItemRead:
    item = get_item_by_id(session, item_id)

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found",
        )

    return item


@router.get("/user/{user_id}", response_model=list[ItemRead])
def read_items_by_user(
    user_id: int,
    session: Session = Depends(get_session),
) -> list[ItemRead]:
    user = get_user_by_id(session, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return get_items_by_user_id(session, user_id)


@router.delete("/{item_id}")
def remove_item(
    item_id: int,
    session: Session = Depends(get_session),
) -> dict[str, str]:
    item = get_item_by_id(session, item_id)

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found",
        )

    delete_item(session, item)
    return {"status": "deleted"}
