from pydantic import BaseModel

class ExtensionRequest(BaseModel):
    course_id: int | None = None
    name: str | None = None
    email: str | None = None
    assignment: str | None = None
    date_submitted: str | None = None
    deadline: str | None = None
    category: str | None = None
    reason: str | None = None
    approved: bool | None = None
    approver: str | None = None
    note: str | None = None