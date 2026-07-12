from dotenv import load_dotenv
from fastapi import FastAPI
from app.api.keyword import router as keyword_router

# Load environment variables from .env
load_dotenv()

app = FastAPI(
    title="AI SEO Keyword Intelligence Tool",
    version="1.0.0"
)

app.include_router(keyword_router)