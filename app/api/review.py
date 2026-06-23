from fastapi import APIRouter

from app.models import (
    CodeReviewRequest,
    CodeReviewResult,
)
from app.services import ReviewService

router = APIRouter(prefix="/review", tags=["review"])
review_service = ReviewService()


@router.post("/code", response_model=CodeReviewResult)
def review_code(request: CodeReviewRequest) -> CodeReviewResult:
    return review_service.review_code(request)
