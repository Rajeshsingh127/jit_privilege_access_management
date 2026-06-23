from sqlalchemy.orm import Session
from app.models.access_requests import AccessRequests
from app.schema.access_request import AccessRequestCreate,AccessRequestResponse

def create_access_requests(db: Session,payload: AccessRequestCreate,user_id: int) -> AccessRequestResponse:
    access_request = AccessRequests(user_id = user_id, **payload.model_dump())
    db.add(access_request)
    db.commit()
    db.refresh(access_request)
    return AccessRequestResponse.model_validate(access_request)


def get_access_requests(db: Session) -> AccessRequestResponse:
    users = db.query(AccessRequests).all()
    return users
    
def get_access_request_by_id(db: Session,request_id: int) -> AccessRequestResponse:
    access_request = db.query(AccessRequests).filter(AccessRequests.id == request_id).first()
    return access_request
