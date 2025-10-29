from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])


@router.get("")
async def read_all_users():
    return [{"username": "johndoe"}, {"username": "rashidkumar"}]


@router.get("/me")
async def get_current_user():
    return {"username": "somefakeusername"}


@router.get("/{username}")
async def get_user(username: str):
    return {"username": username}
