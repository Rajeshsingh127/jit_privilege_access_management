from sqlalchemy.orm import Session
from app.models.audit_log import AuditLog
from app.schema.audit_log import AuditLogResponse

def create_audit_log(db: Session, action: str, request_id: int, user_id: int):
    auditlog = AuditLog(action=action, user_id=user_id, request_id=request_id)
    db.add(auditlog)
    db.commit()
    db.refresh(auditlog)
    return auditlog


def get_audit_logs(db: Session) -> list[AuditLog]:
    return db.query(AuditLog).order_by(AuditLog.created_at.desc()).all()