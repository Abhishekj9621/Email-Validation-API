from fastapi import APIRouter
from app.models.request import EmailRequest
from app.services.verifier import verify_email


router = APIRouter()

@router.post("/validate")
def validate_email(req: EmailRequest):
    return verify_email(req.email)