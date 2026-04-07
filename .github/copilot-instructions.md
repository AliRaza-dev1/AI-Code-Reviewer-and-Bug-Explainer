# AI Code Reviewer & Bug Explainer - Copilot Instructions

## Project Overview

This is an AI-powered code review system with:
- **Backend**: Python FastAPI application with LangChain and OpenAI/Claude integration
- **Frontend**: Bootstrap HTML/CSS/JavaScript web interface
- **Purpose**: Automated code analysis, bug detection, and improvement suggestions

## Architecture

### Backend Structure
- `app.py` - FastAPI application with endpoints for code review
- `config.py` - Configuration and environment settings
- `models.py` - Pydantic request/response models
- `ai_analyzer.py` - LangChain integration with AI models
- `language_detector.py` - Programming language detection
- `requirements.txt` - Python dependencies

### Frontend Structure
- `index.html` - Main interface with Bootstrap
- `style.css` - Custom styling
- `script.js` - API communication and UI interactions

## Key Features

1. **Multi-language Support**: Python, JavaScript, Java, C++, C
2. **Automatic Language Detection**: Identifies code language with confidence score
3. **Code Analysis**: Detects bugs, security issues, performance problems
4. **Explanations**: Provides detailed explanations in plain English
5. **Code Improvements**: Suggests optimized code versions
6. **Interactive UI**: Real-time results display

## Development Guidelines

### When Modifying Backend
- Update requirements.txt when adding packages
- Maintain pydantic model definitions for API validation
- Update config.py for new settings
- Test API endpoints at `/docs`

### When Modifying Frontend
- Keep Bootstrap for responsive design
- Use existing CSS variables (--primary-color, etc.)
- Test with different code samples
- Ensure CORS configuration matches API setup

### When Adding Languages
1. Add to `LANGUAGE_EXTENSIONS` in config.py
2. Add detection patterns in language_detector.py
3. Update frontend language select
4. Test with sample code

## Configuration

- `.env` file contains API keys and model settings
- `config.py` has application settings
- Frontend uses `API_BASE_URL` in script.js
- CORS origins must match frontend URL

## Common Tasks

### Adding API Endpoint
1. Create request/response models in models.py
2. Add route in app.py
3. Document with docstrings
4. Test with swagger docs at /docs

### Improving Language Detection
1. Add patterns to `LANGUAGE_PATTERNS` in language_detector.py
2. Add keywords to `LANGUAGE_KEYWORDS`
3. Test with various code samples
4. Check confidence scores

### Modifying UI
1. Edit frontend/index.html for structure
2. Update frontend/style.css for styling
3. Add/modify event listeners in frontend/script.js
4. Test responsive design

## Testing

- Backend: Use Swagger UI at http://localhost:8000/docs
- Frontend: Test various code samples in different languages
- Test auto-detection with code without language selection
- Verify error handling and user feedback

## Deployment Notes

- Ensure .env file with valid API keys
- Set DEBUG=False in production
- Configure ALLOWED_ORIGINS for frontend URL
- Use production-grade ASGI server (gunicorn)
- Implement rate limiting for API

## Dependencies to Know

- **FastAPI**: Modern Python web framework
- **LangChain**: Framework for LLM applications
- **Pydantic**: Data validation using Python type hints
- **Bootstrap 5**: CSS framework for frontend
- **Highlight.js**: Code syntax highlighting

## Known Limitations

- Depends on external AI APIs (requires internet)
- Response quality depends on AI model version
- Free API tiers have usage limits
- Analysis accuracy varies by language and code complexity

## Quick Start Commands

```bash
# Setup
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r backend/requirements.txt

# Run backend
cd backend
python app.py

# Frontend - open frontend/index.html in browser with live server
```
