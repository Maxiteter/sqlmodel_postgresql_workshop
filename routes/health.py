from fastapi import APIRouter


router = APIRouter(tags=["Health"])


@router.get("/")
def root() -> dict[str, str]:
    return {"message": "SQLModel PostgreSQL workshop API is running"}
