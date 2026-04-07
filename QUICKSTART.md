# Quick Start Guide

## Getting Started with AI Code Reviewer

### Step 1: Configure API Keys
1. Copy `.env.example` to `.env`
2. Get API keys:
   - **OpenAI**: Visit https://platform.openai.com/account/api-keys
   - **Claude**: Visit https://console.anthropic.com/
3. Add keys to `.env`:
   ```
   OPENAI_API_KEY=your_key_here
   CLAUDE_API_KEY=your_key_here
   ```

### Step 2: Setup Backend
```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Start Backend
```bash
# From backend directory
python app.py
```
Output should show: `Application startup complete [Uvicorn running]`

### Step 4: Open Frontend
1. **Option A - VS Code Live Server** (Recommended)
   - Open `frontend/index.html` in VS Code
   - Right-click → "Open with Live Server"
   - Opens at `http://localhost:5500`

2. **Option B - Direct Browser**
   - Open `frontend/index.html` directly
   - Works locally but may have CORS issues

### Step 5: Test the System
1. Paste some Python code:
   ```python
   def add(a, b):
       result = a + b
       print(result)
       return result
   ```
2. Click "Review Code"
3. View results in real-time!

## Important Notes

- ⚠️ Keep `.env` file private - never commit to git
- ✓ Backend must be running before using frontend
- ✓ Frontend should be on allowed origin (localhost:5500 or localhost:3000)
- ✓ API responses typically take 2-5 seconds

## API Documentation

While backend is running, visit: `http://localhost:8000/docs`

This shows all available endpoints with test capabilities.

## Troubleshooting

**CORS Error?**
- Ensure backend is running on port 8000
- Check ALLOWED_ORIGINS in config.py

**API Key Error?**
- Verify keys in .env are correct
- Check keys have proper permissions

**Port 8000 already in use?**
- Change PORT in .env to 8001 or kill process using 8000

## Project Files

```
└── ai-code-reviewer/
    ├── backend/
    │   ├── app.py              ← Main FastAPI app
    │   ├── config.py           ← Settings
    │   ├── models.py           ← Data models
    │   ├── ai_analyzer.py      ← AI integration
    │   ├── language_detector.py ← Language detection
    │   └── requirements.txt    ← Dependencies
    ├── frontend/
    │   ├── index.html          ← Main page
    │   ├── style.css           ← Styling
    │   └── script.js           ← Interactions
    ├── README.md               ← Full documentation
    ├── .env.example            ← Config template
    └── .gitignore              ← Git configuration
```

## Next Steps

1. Review the [README.md](README.md) for detailed documentation
2. Check [.github/copilot-instructions.md](.github/copilot-instructions.md) for development guidelines
3. Customize AI models in `.env` (gpt-4, gpt-3.5-turbo, claude-2)
4. Test with various programming languages

## Support & Customization

- **Change AI Model**: Edit `AI_MODEL` in `.env`
- **Add New Language**: See Development section in README.md
- **Modify Analysis**: Edit prompt templates in `ai_analyzer.py`
- **Customize UI**: Modify `frontend/style.css` and `index.html`

Happy coding! 🚀
