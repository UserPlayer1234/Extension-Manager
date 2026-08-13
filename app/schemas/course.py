from pydantic import BaseModel

class Course(BaseModel):
    id: int | None = None
    user_id: str | None = None
    name: str | None = None
    form_id: str | None = None
    form_url: str | None = None