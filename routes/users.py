from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from database import get_session
from models.users import UserCreate, UserRead
from repositories.users import create_user, get_user_by_id, get_users


router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_new_user(
    user_data: UserCreate,
    session: Session = Depends(get_session),
) -> UserRead:
    return create_user(session, user_data)


@router.get("/", response_model=list[UserRead])
def read_users(session: Session = Depends(get_session)) -> list[UserRead]:
    return get_users(session)


@router.get("/{user_id}", response_model=UserRead)
def read_user(
    user_id: int,
    session: Session = Depends(get_session),
) -> UserRead:
    user = get_user_by_id(session, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return user
