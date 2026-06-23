from datetime import datetime
from pydantic import BaseModel

class AccessRequestCreate(BaseModel):
    resource_id: int
    reason: str
    expires_at: datetime | None = None 

class AccessRequestResponse(BaseModel):
    resource_id: int
    user_id: int
    id: int
    reason: str
    status: str
    requested_at: datetime
    expires_at: datetime | None = None

    model_config = {
        "from_attributes" : True
    }