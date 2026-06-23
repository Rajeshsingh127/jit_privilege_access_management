from pydantic import BaseModel
from datetime import datetime
class AuditLogResponse(BaseModel):
    id: int
    action: str
    request_id: int
    user_id: int
    created_at: datetime

    model_config= {
        'from_attributes': True
    }