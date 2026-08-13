from fastapi import APIRouter, Request

from app.schemas.extension import ExtensionRequest
from app.services.database import get_db, get_write_lock
import app.schemas.queries as query

router = APIRouter()

@router.post('/')
def insert_extension(request: Request, extension: ExtensionRequest):
    db = get_db(request.app)
    lock = get_write_lock()

    with lock:
        cursor = db.execute(query.INSERT_EXTENSION, {
            'course_id': extension.course_id,
            'name': extension.name,
            'email': extension.email,
            'assignment': extension.assignment,
            'date_submitted': extension.date_submitted,
            'deadline': extension.deadline,
            'category': extension.category,
            'reason': extension.reason
        })
        db.commit()

    return {'extension_id': cursor.lastrowid}

@router.get('/', response_model=list[ExtensionRequest])
def retrieve_all_extensions(request: Request):
    db = get_db(request.app)
    lock = get_write_lock()

    with lock:
        cursor = db.execute(query.SELECT_ALL_EXTENSIONS, {
            
        })
        db.commit()

    return cursor.fetchall()

@router.patch('/{extension_id}')
def update_extension(request: Request, extension_id: int, extension: ExtensionRequest):
    db = get_db(request.app)
    lock = get_write_lock()

    with lock:
        db.execute(query.UPDATE_EXTENSION, {
            'approved': extension.approved,
            'approver': extension.approver,
            'note': extension.note,
            'id': extension_id
        })
        db.commit()

    return {'status': 'ok'}

@router.get('/{extension_id}', response_model=ExtensionRequest)
def retrieve_extension(request: Request, extension_id: int):
    db = get_db(request.app)
    lock = get_write_lock()

    with lock:
        cursor = db.execute(query.SELECT_EXTENSION, {
            'id': extension_id
        })
        db.commit()

    return cursor.fetchone()