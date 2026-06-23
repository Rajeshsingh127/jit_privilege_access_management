from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.auth.dependencies import require_admin
from app.repositories.audit_log import get_audit_logs
from app.schema.audit_log import AuditLogResponse
from app.db.session import get_db

router = APIRouter(prefix="/audit", tags=["audit logs"])


@router.get("/", response_model=list[AuditLogResponse], dependencies=[Depends(require_admin)])
def list_audit_logs(db: Session = Depends(get_db)):
    return get_audit_logs(db)
