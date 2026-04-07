"""
Pydantic models for request/response validation.
"""
from pydantic import BaseModel
from typing import List, Optional


class CodeReviewRequest(BaseModel):
    """Request model for code review."""
    code: str
    language: Optional[str] = None


class IssueDetail(BaseModel):
    """Model for individual code issue."""
    severity: str  # "critical", "warning", "info"
    line_number: Optional[int] = None
    issue_type: str  # "bug", "security", "performance", "style", "logic"
    description: str
    explanation: str


class ImprovedCode(BaseModel):
    """Model for improved code suggestion."""
    original_code: str
    improved_code: str
    improvements: List[str]


class CodeReviewResponse(BaseModel):
    """Response model for code review."""
    detected_language: str
    is_valid_code: bool
    issues: List[IssueDetail]
    improved_code: str
    summary: str
    suggestions: List[str]


class LanguageDetectionResponse(BaseModel):
    """Response model for language detection."""
    detected_language: str
    confidence: float
    file_extensions: List[str]
