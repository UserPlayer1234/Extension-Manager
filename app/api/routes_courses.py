from fastapi import APIRouter, Request

from app.schemas.course import Course
from app.services.database import query_database
import app.schemas.queries as query

from app.api.routes_extension import router as extension_router

router = APIRouter()

router.include_router(extension_router, prefix='/{course_id}/extensions')

@router.post('/')
def insert_course(request: Request, course: Course):
    cursor = query_database(request, query.INSERT_COURSE, {
        'user_id': course.user_id,
        'name': course.name,
        'form_id': course.form_id,
        'form_url': course.form_url
        })

    return {'course_id': cursor.lastrowid}

@router.get('/', response_model=list[Course])
def retrieve_all_courses(request: Request):
    sessionid = request.cookies.get('session-id')
    cursor = query_database(request, query.SELECT_ALL_COURSES, {
        'user_id': '1'
        })

    return cursor.fetchall()

@router.get('/{course_id}', response_model=Course)
def retrieve_course(request: Request, course_id: int):
    cursor = query_database(request, query.SELECT_COURSE, {
        'id': course_id
        })
 
    return cursor.fetchone()