from app.analytics.engine import analyze_keyword
from app.services.search_volume import get_search_volume
from app.services.serp_service import get_google_results
from fastapi import APIRouter
from app.schemas.keyword import KeywordRequest
from app.services.serp_service import get_google_results
from app.parsers.serp_parser import parse_serp_results

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "Welcome to the AI SEO Keyword Intelligence Tool!"
    }


@router.post("/analyze")
def analyze(request: KeywordRequest):

    serp_data = get_google_results(request.keyword)

    volume_data = get_search_volume(request.keyword)

    result = analyze_keyword(
        request.keyword,
        serp_data,
        volume_data
    )

    return result