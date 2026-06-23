from app.repositories.audit_log import create_audit_log
from sqlalchemy.orm import Session
from app.models.audit_log import AuditLog

def Create_logs(db: Session,user_id, request_id, action):
    audit = AuditLog(user_id = user_id,action = action, request_id = request_id)
    db.add(audit)
    
    return audit