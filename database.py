from collections.abc import Generator

from sqlmodel import Session, create_engine


DATABASE_URL = "postgresql+psycopg2://username:password@localhost/dbname"

engine = create_engine(DATABASE_URL, echo=True)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
