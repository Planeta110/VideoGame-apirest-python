from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def all_games():
    return {"Games ok"}

@router.post("/")
def prueba():
    return {"Ok"}