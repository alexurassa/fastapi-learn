from fastapi import FastAPI
import db
from routers import route_users


app = FastAPI(lifespan=db.lifespan)
app.include_router(route_users.router)
