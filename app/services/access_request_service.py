from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.schema.access_request import AccessRequestCreate
from app.repositories.access_request import create_access_requests, get_access_request_by_id
from app.services.audit_log import Create_logs


def request_access(db: Session, payload: AccessRequestCreate, user_id: int):
    return create_access_requests(db=db, user_id=user_id, payload=payload)


def get_request_by_id(db: Session, request_id: int):
    response = get_access_request_by_id(request_id=request_id, db=db)
    if response is None:
        raise HTTPException(
            status_code=404,
            detail="Access request not found",
        )
    return response


def approve_request_access(db: Session, request_id: int, user_id: int):
    request = get_access_request_by_id(request_id=request_id, db=db)
    if request is None:
        raise HTTPException(status_code=404, detail="not found")

    if request.status == "APPROVED":
        raise HTTPException(status_code=400, detail="request already approved")

    request.status = "APPROVED"
    Create_logs(db=db, user_id=user_id, request_id=request_id, action=request.status)
    db.commit()
    db.refresh(request)
    return request


def reject_access_request(db: Session, request_id: int, user_id: int):
    request = get_access_request_by_id(db=db, request_id=request_id)
    if request is None:
        raise HTTPException(status_code=404, detail="not found")

    if request.status == "REJECTED":
        raise HTTPException(status_code=400, detail="request already rejected")

    request.status = "REJECTED"
    Create_logs(db=db, user_id=user_id, request_id=request_id, action=request.status)
    db.commit()
    db.refresh(request)
    return request
