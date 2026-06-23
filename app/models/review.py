from enum import StrEnum

from pydantic import BaseModel, Field


class ReviewCategory(StrEnum):
    ARCHITECTURE = "architecture"
    KOTLIN = "kotlin"
    COMPOSE = "compose"
    PERFORMANCE = "performance"
    ACCESSIBILITY = "accessibility"
    SECURITY = "security"
    TESTING = "testing"
    READABILITY = "readability"


class ReviewSeverity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class CodeReviewRequest(BaseModel):
    code: str = Field(min_length=1)
    context: str | None = None


class ReviewFinding(BaseModel):
    category: ReviewCategory
    severity: ReviewSeverity
    line_reference: str | None = None
    problem: str = Field(min_length=1)
    suggestion: str = Field(min_length=1)
    example_fix: str | None = None
    confidence: float = Field(ge=0, le=1)


class CodeReviewResult(BaseModel):
    summary: str = Field(min_length=1)
    overall_score: int = Field(ge=0, le=100)
    findings: list[ReviewFinding]
