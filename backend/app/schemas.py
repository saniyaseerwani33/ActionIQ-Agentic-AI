from pydantic import BaseModel, ConfigDict
from datetime import datetime

class EmailOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    sender: str
    subject: str
    body: str
    received_at: datetime
    category: str
    summary: str
    is_read: bool

class TaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email_id: int | None
    title: str
    deadline: str
    priority: str
    reason: str
    status: str
    created_at: datetime

class TaskStatusUpdate(BaseModel):
    status: str

class AnalyzeRequest(BaseModel):
    email_id: int
    use_ai: bool = True

class AnalysisOut(BaseModel):
    email_id: int
    category: str
    summary: str
    extracted_tasks: list[dict]
    reply_draft: str
    mode: str
