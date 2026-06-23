from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.models import (
    CodeReviewRequest,
    CodeReviewResult,
)
from app.services import MissingOpenAIAPIKeyError, OpenAIReviewClient, ReviewService

router = APIRouter(prefix="/review", tags=["review"])


def get_review_service() -> ReviewService:
    return ReviewService(review_client=OpenAIReviewClient())


@router.post("/code", response_model=CodeReviewResult)
def review_code(
    request: CodeReviewRequest,
    review_service: Annotated[ReviewService, Depends(get_review_service)],
) -> CodeReviewResult:
    try:
        return review_service.review_code(request)
    except MissingOpenAIAPIKeyError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="OpenAI API key is not configured.",
        ) from exc
