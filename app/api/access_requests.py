from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.schema.access_request import AccessRequestCreate,AccessRequestResponse
from app.db.session import get_db
from app.services.access_request_service import request_access,get_request_by_id,approve_request_access,reject_access_request
from app.repositories.access_request import get_access_requests
from app.auth.dependencies import get_current_user,require_admin

router = APIRouter(prefix="/access-requests",tags=["access requests"])

@router.post("/", response_model=AccessRequestResponse)
def create_request(payload: AccessRequestCreate,db: Session = Depends(get_db), user = Depends(get_current_user)):
    return request_access(db=db, payload=payload, user_id=user.id)

@router.get("/",response_model=list[AccessRequestResponse], dependencies=[Depends(require_admin)])
def get_request(db: Session= Depends(get_db)):
    return get_access_requests(db=db)

@router.get("/{request_id}", response_model=AccessRequestResponse, dependencies=[Depends(require_admin)])
def get_request_by_id_api(request_id: int,db: Session = Depends(get_db)):
    return get_request_by_id(db=db,request_id = request_id)

@router.put("/{request_id}/approve",response_model=AccessRequestResponse)
def approve_request(request_id: int, db: Session = Depends(get_db),user = Depends(require_admin)):
    return approve_request_access(request_id=request_id,db=db,user_id =  user.id)

@router.put("/{request_id}/reject",response_model=AccessRequestResponse)
def reject_request(request_id:int, db: Session = Depends(get_db),user = Depends(require_admin)):
    return reject_access_request(request_id=request_id,db=db, user_id = user.id)