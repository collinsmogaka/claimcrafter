import boto3
from app.config import settings
import uuid
from datetime import datetime, timedelta

def generate_presigned_url(filename: str, content_type: str):
    s3 = boto3.client(
        "s3",
        aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
        region_name=settings.AWS_REGION,
    )

    key = f"uploads/{uuid.uuid4()}-{filename}"

    url = s3.generate_presigned_url(
        "put_object",
        Params={
            "Bucket": settings.S3_BUCKET_NAME,
            "Key": key,
            "ContentType": content_type
        },
        ExpiresIn=3600
    )

    return {"upload_url": url, "file_key": key}
