from fastapi import FastAPI

from app.api.users import router as users_router
from app.api.resources import router as resource_router
from app.api.access_requests import router as access_request_router
from app.api.audit_log import router as audit_router
from app.api.auth import router as auth_router

app = FastAPI(title="JIT PAM", version="1.0.0")


@app.get("/")
def root():
    return {"status": "running"}


app.include_router(users_router)
app.include_router(resource_router)
app.include_router(access_request_router)
app.include_router(audit_router)
app.include_router(auth_router)
