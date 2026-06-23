from pydantic import BaseModel

class ResourceCreate(BaseModel):
    name: str
    description: str | None = None 

class ResourceResponse(BaseModel):
    id: int
    name: str
    description: str  | None
    is_active: bool
    
    model_config= {
        'from_attributes': True
    }