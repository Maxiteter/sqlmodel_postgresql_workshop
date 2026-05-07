from sqlmodel import Session, select

from models.users import User, UserCreate


def create_user(session: Session, user_data: UserCreate) -> User:
    user = User.model_validate(user_data)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def get_user_by_id(session: Session, user_id: int) -> User | None:
    return session.get(User, user_id)


def get_users(session: Session) -> list[User]:
    statement = select(User)
    return list(session.exec(statement).all())
