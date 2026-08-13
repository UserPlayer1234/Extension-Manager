from fastapi import APIRouter, Response, Request
import uuid
from datetime import datetime, timedelta, timezone
import app.services.authorize as auth
from app.services.database import query_database
import app.schemas.queries as query
import random

TEST_USER = 'user'
SESSION_TIME = timedelta(days=1)

router = APIRouter()

@router.post('/')
def create_session(request: Request, response: Response):
    # Generating session
    sessionid = str(uuid.uuid4())
    while query_database(request, query.CHECK_SESSION, {
        'session_id': sessionid
    }).fetchone().get(query.EXISTS_SESSION):
        sessionid = str(uuid.uuid4())

    print(f'Successful: Creating session {sessionid}')

    expire_date = datetime.now() + SESSION_TIME

    query_database(request, query.INSERT_SESSION, {
        'session_id': sessionid,
        'user_id': TEST_USER,
        'expires_at': expire_date
    })

    # Setting cookie for session
    response.set_cookie(
        key = 'session-id',
        value = sessionid,
        httponly = True,
        secure = True,
        samesite = 'strict',
        expires = expire_date.astimezone(timezone.utc)
        )
    
    return {'status': 'ok'}

@router.get('/a/clear')
def test(request: Request):
    query_database(request, query.CLEAR_SESSIONS)
    return {'status': 'all sessions cleared'}