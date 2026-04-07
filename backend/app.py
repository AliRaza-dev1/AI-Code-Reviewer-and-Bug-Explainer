"""
FastAPI application for AI Code Reviewer backend.
"""
from fastapi import FastAPI, HTTPException, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import config
from models import CodeReviewRequest, CodeReviewResponse, LanguageDetectionResponse
from language_detector import LanguageDetector
from ai_analyzer import CodeAnalyzer

# Initialize FastAPI app
app = FastAPI(
    title="AI Code Reviewer API",
    description="AI-powered code review and bug detection system",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize analyzer
analyzer = CodeAnalyzer()
detector = LanguageDetector()


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "AI Code Reviewer API",
        "version": "1.0.0",
        "docs": "/docs",
        "supported_languages": config.SUPPORTED_LANGUAGES
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "AI Code Reviewer"}


@app.post("/detect-language", response_model=LanguageDetectionResponse)
async def detect_language(request: CodeReviewRequest):
    """
    Detect programming language of submitted code.
    
    Args:
        request: Code review request with code
        
    Returns:
        Detected language and confidence
    """
    try:
        if not request.code or not request.code.strip():
            raise HTTPException(status_code=400, detail="Code cannot be empty")

        detected_lang, confidence = detector.detect_language(request.code)
        file_exts = detector.get_file_extensions(detected_lang)

        return LanguageDetectionResponse(
            detected_language=detected_lang,
            confidence=confidence,
            file_extensions=file_exts
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Language detection failed: {str(e)}")


@app.post("/review", response_model=CodeReviewResponse)
async def review_code(request: CodeReviewRequest):
    """
    Review code for bugs, security issues, and improvements.
    
    Args:
        request: Code review request
        
    Returns:
        Code review analysis results
    """
    try:
        if not request.code or not request.code.strip():
            raise HTTPException(status_code=400, detail="Code cannot be empty")

        # Detect language if not provided
        if not request.language:
            detected_lang, confidence = detector.detect_language(request.code)
            if detected_lang == "unknown":
                raise HTTPException(
                    status_code=400,
                    detail="Could not detect programming language. Please specify language."
                )
        else:
            detected_lang = request.language.lower()
            if detected_lang not in config.SUPPORTED_LANGUAGES:
                raise HTTPException(
                    status_code=400,
                    detail=f"Language {detected_lang} not supported. Supported: {config.SUPPORTED_LANGUAGES}"
                )

        # Analyze code
        analysis = analyzer.analyze_code(request.code, detected_lang)

        # Format issues
        issues = []
        for issue in analysis.get("issues", []):
            issues.append({
                "severity": issue.get("severity", "info"),
                "line_number": issue.get("line_number"),
                "issue_type": issue.get("issue_type", "unknown"),
                "description": issue.get("description", ""),
                "explanation": issue.get("explanation", "")
            })

        return CodeReviewResponse(
            detected_language=detected_lang,
            is_valid_code=analysis.get("is_valid_code", True),
            issues=issues,
            improved_code=analysis.get("improved_code", request.code),
            summary=analysis.get("summary", ""),
            suggestions=analysis.get("suggestions", [])
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Code review failed: {str(e)}")


@app.post("/explain")
async def explain_issue(code: str, issue: str, language: str = None):
    """
    Get detailed explanation of a code issue.
    
    Args:
        code: Source code
        issue: Issue description
        language: Programming language
        
    Returns:
        Detailed explanation
    """
    try:
        if not code or not issue:
            raise HTTPException(status_code=400, detail="Code and issue are required")

        if not language:
            detected_lang, _ = detector.detect_language(code)
            language = detected_lang

        explanation = analyzer.explain_issue(code, issue, language)
        return {"explanation": explanation}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Explanation generation failed: {str(e)}")


@app.post("/improve")
async def improve_code(code: str, language: str = None):
    """
    Get code improvement suggestions.
    
    Args:
        code: Source code
        language: Programming language
        
    Returns:
        Improved code with suggestions
    """
    try:
        if not code:
            raise HTTPException(status_code=400, detail="Code is required")

        if not language:
            detected_lang, _ = detector.detect_language(code)
            language = detected_lang

        improvements = analyzer.suggest_improvements(code, language)
        return {"improvements": improvements}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Code improvement failed: {str(e)}")


if __name__ == "__main__":
    uvicorn.run(
        app,
        host=config.HOST,
        port=config.PORT,
        reload=config.DEBUG
    )
