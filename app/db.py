from sqlmodel import SQLModel, create_engine, Session
from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from typing import Annotated

db_url = "sqlite:///db.db"
db_engine = create_engine(db_url, connect_args={"check_same_thread": False})


def create_db_and_tables():
    SQLModel.metadata.create_all(db_engine)


def get_session():
    with Session(db_engine) as session:
        yield session


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


SessionDep = Annotated[Session, Depends(get_session)]
