import sqlite3
import threading
from fastapi import FastAPI, Request
from contextlib import asynccontextmanager

import app.schemas.queries as query

db_lock = threading.Lock()

def dict_factory(cursor, row):
    return {col[0]: row[i] for i, col in enumerate(cursor.description)}

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db = sqlite3.connect(
        "term.db",
        check_same_thread=False
    )
    app.state.db.row_factory = dict_factory

    app.state.db.execute(query.CREATE_EXTENSIONS_TBL)
    app.state.db.execute(query.CREATE_USERS_TBL)
    app.state.db.execute(query.CREATE_COURSES_TBL)
    app.state.db.execute(query.CREATE_SESSIONS_TBL)

    yield

    app.state.db.close()

def get_db(app: FastAPI) -> sqlite3.Connection:
    return app.state.db

def get_write_lock():
    return db_lock

def query_database(request: Request, query: str, data: dict[str, type] = {}):
    db = get_db(request.app)
    lock = get_write_lock()

    with lock:
        cursor = db.execute(query, data)
        db.commit()

    return cursor