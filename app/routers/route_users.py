from fastapi import APIRouter, Query, HTTPException
from typing import Annotated
from db import SessionDep
from sqlmodel import select
from models.user import UserPublic, UserCreate, UserModel, UserUpdate

router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={404: {"description": "User not found"}},
)


@router.get("/", response_model=list[UserPublic])
async def get_users(
    session: SessionDep,
    limit: Annotated[int | None, Query(ge=0, le=100)] = None,
    offset: Annotated[int | None, Query(ge=0)] = None,
):
    users = session.exec(select(UserModel).limit(limit).offset(offset)).all()
    return users


@router.post("/", response_model=UserPublic)
async def create_user(payload: UserCreate, session: SessionDep):
    user_data = UserModel.model_validate(payload)
    session.add(user_data)
    session.commit()
    session.refresh(user_data)
    return user_data


@router.get("/{user_id}", response_model=UserPublic)
async def get_user(user_id: int, session: SessionDep):
    user_data = session.get(UserModel, user_id)
    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    return user_data


@router.patch("/{user_id}", response_model=UserPublic)
async def update_user(session: SessionDep, user_id: int, payload: UserUpdate):
    user_db = session.get(UserModel, user_id)
    if not user_db:
        raise HTTPException(status_code=404, detail="User not found")
    updates = payload.model_dump(exclude_unset=True)
    user_db.sqlmodel_update(updates)
    session.add(user_db)
    session.commit()
    session.refresh(user_db)
    return user_db


@router.delete("/{user_id}", response_model=dict[str, bool])
async def delete_user(session: SessionDep, user_id: int):
    user = session.get(UserModel, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    session.delete(user)
    session.commit()
    return {"ok": True}
