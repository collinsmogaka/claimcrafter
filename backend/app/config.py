from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    AWS_REGION: str = "us-east-1"
    S3_BUCKET_NAME: str
    
    DATABASE_URL: str
    FRONTEND_URL: str = "https://yourfrontend.vercel.app"
    
    class Config:
        env_file = ".env"

settings = Settings()
