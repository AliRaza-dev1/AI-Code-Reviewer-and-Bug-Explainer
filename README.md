# AI Code Reviewer & Bug Explainer

An intelligent, AI-powered code review system that automatically detects bugs, security vulnerabilities, and code quality issues. The system analyzes programming code and provides detailed explanations and improvement suggestions.

## Features

- **Automatic Code Analysis**: Uses AI models to detect bugs, errors, and inefficient patterns
- **Multi-Language Support**: Supports Python, JavaScript, Java, C++, and C
- **Auto Language Detection**: Automatically identifies the programming language
- **Detailed Explanations**: Provides human-readable explanations of detected issues
- **Code Improvements**: Suggests corrected and optimized versions of code
- **Interactive Web Interface**: User-friendly UI for easy code submission and result viewing
- **Security Analysis**: Identifies potential security vulnerabilities
- **Performance Analysis**: Suggests performance optimizations

## Project Structure

```
ai-code-reviewer/
├── backend/
│   ├── app.py                 # FastAPI application
│   ├── config.py              # Configuration settings
│   ├── models.py              # Pydantic models
│   ├── ai_analyzer.py         # AI analysis logic
│   ├── language_detector.py   # Language detection
│   └── requirements.txt       # Python dependencies
├── frontend/
│   ├── index.html             # Main HTML interface
│   ├── style.css              # Custom CSS styles
│   └── script.js              # Frontend JavaScript
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore file
└── README.md                  # This file
```

## System Architecture

The system follows a three-layer architecture:

1. **User Interface Layer**: HTML, JavaScript, Bootstrap frontend for user interaction
2. **Application Layer**: Python FastAPI backend for request processing
3. **AI Processing Layer**: External AI APIs (OpenAI/Claude) for code analysis

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- API keys for:
  - OpenAI API (for GPT models)
  - Anthropic API (for Claude models)
- Modern web browser
- VS Code or any code editor

## Installation

### 1. Clone or Extract the Project

```bash
cd ai-code-reviewer
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
# Copy example to actual .env file
cp .env.example .env

# Edit .env with your API keys
# Windows: type .env (then edit in your editor)
# macOS/Linux: nano .env
```

Add your API keys:
```
OPENAI_API_KEY=sk-xxxxxxxxxx
CLAUDE_API_KEY=sk-ant-xxxxxxxxxxxxx
AI_MODEL=gpt-3.5-turbo
```

## Usage

### Start Backend Server

```bash
cd backend
python app.py
```

The server will start at `http://localhost:8000`

API Documentation available at: `http://localhost:8000/docs`

### Open Frontend

Option 1: Using VS Code Live Server
- Open `frontend/index.html` in VS Code
- Right-click and select "Open with Live Server"
- Typically opens at `http://localhost:5500`

Option 2: Direct File Access
- Open `frontend/index.html` directly in your browser
- Note: Direct file access may cause CORS issues in some browsers.
  Use Live Server or a simple local HTTP server when possible.

### Review Code

1. Paste your code into the text editor
2. Select programming language (or leave for auto-detection)
3. Click "Review Code"
4. View analysis results, improved code, and suggestions

## API Endpoints

### POST `/review`
Analyze code for bugs and issues.

**Request:**
```json
{
  "code": "your code here",
  "language": "python"  // optional
}
```

**Response:**
```json
{
  "detected_language": "python",
  "is_valid_code": true,
  "issues": [
    {
      "severity": "warning",
      "line_number": 5,
      "issue_type": "performance",
      "description": "Inefficient loop",
      "explanation": "Consider using list comprehension..."
    }
  ],
  "improved_code": "improved code here",
  "summary": "Overall analysis summary",
  "suggestions": ["suggestion 1", "suggestion 2"]
}
```

### POST `/detect-language`
Detect programming language.

**Request:**
```json
{
  "code": "your code here"
}
```

**Response:**
```json
{
  "detected_language": "python",
  "confidence": 0.95,
  "file_extensions": [".py"]
}
```

### GET `/health`
Check API health.

**Response:**
```json
{
  "status": "healthy",
  "service": "AI Code Reviewer"
}
```

## Supported Languages

- **Python** (.py)
- **JavaScript** (.js, .jsx, .ts, .tsx)
- **Java** (.java)
- **C++** (.cpp, .cc, .cxx, .hpp)
- **C** (.c, .h)

## Configuration

Edit `backend/config.py` or `.env` file:

| Parameter | Default | Description |
|-----------|---------|-------------|
| AI_MODEL | gpt-3.5-turbo | AI model to use (gpt-4, gpt-3.5-turbo, claude) |
| MAX_TOKENS | 2000 | Maximum tokens in API response |
| HOST | 0.0.0.0 | API server host |
| PORT | 8000 | API server port |
| DEBUG | False | Enable debug mode |

## Dependencies

### Backend
- `fastapi`: Web framework
- `uvicorn`: ASGI server
- `pydantic`: Data validation
- `langchain`: LLM framework
- `openai`: OpenAI API client
- `anthropic`: Claude API client
- `python-dotenv`: Environment variable management

### Frontend
- Bootstrap 5: CSS framework
- Highlight.js: Code syntax highlighting
- Vanilla JavaScript: No additional frameworks

## Troubleshooting

### Issue: API Key Error
```
Error: Could not authenticate with API
```
**Solution:** Verify API keys in `.env` file and ensure they have correct format

### Issue: CORS Error
```
Access to XMLHttpRequest blocked by CORS policy
```
**Solution:** Check `ALLOWED_ORIGINS` in config.py or .env matches your frontend URL

### Issue: Language Detection Fails
```
Could not detect programming language
```
**Solution:** Explicitly select the language in the UI or ensure code contains language-specific keywords

### Issue: Port Already in Use
```
OSError: [Errno 48] Address already in use
```
**Solution:** Change PORT in .env or kill process using the port

## Performance Notes

- First request may take 5-10 seconds (API call)
- Subsequent requests typically 2-5 seconds
- Response time depends on code length and AI model used
- Ensure internet connectivity for API calls

## Security Considerations

- ⚠️ Never commit `.env` file to version control
- Use environment variables for sensitive data
- Code input is processed securely but not stored
- Consider rate limiting in production
- Validate user input on backend
- Use HTTPS in production

## Future Enhancements

- Integration with Git repositories
- Support for more programming languages
- Automatic pull request review
- Code complexity scoring
- Real-time code analysis while typing
- User authentication and code history
- Batch code review
- Custom AI model fine-tuning
- Integration with IDEs (VS Code extension)

## Development

### Adding a New Language

1. Add language to `LANGUAGE_EXTENSIONS` in `config.py`
2. Add language patterns to `LanguageDetector` in `backend/language_detector.py`
3. Test detection with sample code
4. Update frontend language select options

### Customizing AI Analysis

Modify prompt templates in `backend/ai_analyzer.py` to change analysis behavior.

## License

This project is created for educational and demonstration purposes.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review API documentation at `/docs`
3. Check console logs in browser and terminal
4. Verify environment configuration

## Contributing

Contributions are welcome! Please fork and submit pull requests for improvements.

## Disclaimer

This tool is for educational purposes. AI analysis may not catch all issues. Always conduct thorough manual code reviews in production environments.
