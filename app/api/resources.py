from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth.dependencies import get_current_user
from app.db.session import get_db
from app.schema.resource import ResourceCreate,ResourceResponse
from app.models.resources import Resource

router = APIRouter(
    prefix='/resources',
    tags=["Resources"]
)

@router.post("/",response_model=ResourceResponse)
def create_resource(payload: ResourceCreate,db: Session = Depends(get_db),user = Depends(get_current_user)):
    resource = Resource(name=payload.name, description = payload.description)
    db.add(resource)
    db.commit()
    db.refresh(resource)
    return resource

@router.get("/",response_model=list[ResourceResponse])
def get_resource(db: Session = Depends(get_db), user = Depends(get_current_user)):
    resources = db.query(Resource).all()
    return resources 