from sqlmodel import SQLModel, Field as DBField
from pydantic import EmailStr, BaseModel


class BaseUser(SQLModel):
    username: str = DBField(min_length=3, max_length=30)
    email: EmailStr | None = DBField(max_length=255)


class UserModel(BaseUser, table=True):
    id: int | None = DBField(
        default=None,
        primary_key=True,
    )
    password: str = DBField(min_length=8, max_length=128)


class UserCreate(BaseUser):
    password: str = DBField(min_length=8, max_length=128)


class UserPublic(BaseUser):
    id: int


class UserUpdate(SQLModel):
    username: str | None = DBField(default=None, min_length=3, max_length=30)
    email: EmailStr | None = DBField(default=None, max_length=255)
