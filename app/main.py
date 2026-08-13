from fastapi import FastAPI

from app.services.database import lifespan
from app.api.routes_auth import router as auth_router
from app.api.routes_courses import router as form_router

app = FastAPI(lifespan=lifespan)

@app.get('/')
def test():
    return {'status': 'ok'}

app.include_router(auth_router, prefix='/authorize')
app.include_router(form_router, prefix='/courses')