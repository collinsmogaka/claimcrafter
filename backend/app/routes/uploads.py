from fastapi import APIRouter
from pydantic import BaseModel
from app.services.s3_service import generate_presigned_url

router = APIRouter()

class UploadRequest(BaseModel):
    filename: str
    content_type: str

@router.post("/presign")
def get_upload_url(data: UploadRequest):
    return generate_presigned_url(data.filename, data.content_type)
