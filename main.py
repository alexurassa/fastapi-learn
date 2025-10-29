from typing import Annotated

from sqlmodel import SQLModel, Field, Session, create_engine, select
from fastapi import Depends, FastAPI, HTTPException, Query
from contextlib import asynccontextmanager


class HeroBase(SQLModel):
    name: str = Field(index=True)
    age: int | None = Field(
        default=None,
        index=True,
    )


class Hero(HeroBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    secret_name: str


class HeroPublic(HeroBase):
    id: int


class HeroCreate(HeroBase):
    secret_name: str


class HeroUpdate(SQLModel):
    name: str | None = None
    age: int | None = None
    secret_name: str | None = None


db_name: str = "database.db"
db_url = f"sqlite:///{db_name}"
db_engine = create_engine(db_url, connect_args={"check_same_thread": False})


def create_db_and_tables():
    SQLModel.metadata.create_all(db_engine)


def get_session():
    with Session(db_engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)


@app.post("/heroes", response_model=HeroPublic)
async def create_hero(hero_payload: HeroCreate, session: SessionDep):
    db_hero = Hero.model_validate(hero_payload)
    session.add(db_hero)
    session.commit()
    session.refresh(db_hero)
    return db_hero


@app.get("/heroes", response_model=list[HeroPublic])
async def read_heroes(
    session: SessionDep, offset: int = 0, limit: Annotated[int, Query(ge=0)] = 100
) -> list[Hero]:
    heroes = session.exec(select(Hero).offset(offset).limit(limit)).all()
    return heroes


@app.get("/heroes/{hero_id}", response_model=HeroPublic)
async def read_one_hero(hero_id: int, session: SessionDep) -> Hero:
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(detail="Hero not found", status_code=404)
    return hero


@app.delete("/heroes/{hero_id}")
async def delete_hero(hero_id: int, session: SessionDep) -> dict[str, bool]:
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(detail="Hero not found", status_code=404)
    session.delete(hero)
    session.commit()
    return {"ok": True}


@app.patch("/heroes/{hero_id}", response_model=HeroPublic)
async def update_hero(hero_id: int, hero_updates: HeroUpdate, session: SessionDep):
    """Update a hero"""
    hero_db = session.get(Hero, hero_id)
    if not hero_db:
        raise HTTPException(status_code=404, detail="Hero not found")
    hero_data = hero_updates.model_dump(exclude_unset=True)
    hero_db.sqlmodel_update(hero_data)
    session.add(hero_db)
    session.commit()
    session.refresh(hero_db)
    return hero_db  # fastapi will handle by itself which fields should be returned based on `response_model`
