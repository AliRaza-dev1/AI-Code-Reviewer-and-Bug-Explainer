"""
AI-powered code analyzer using LangChain and external APIs.
"""
from langchain_community.llms import OpenAI, Anthropic
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import json
from typing import Dict, List
import config



class CodeAnalyzer:
    """Analyzes code using AI models."""

    def __init__(self):
        """Initialize the code analyzer with configured AI model."""
        self.model = config.AI_MODEL
        self.max_tokens = config.MAX_TOKENS
        self.llm = None
        try:
            self.llm = self._initialize_model()
        except Exception as e:
            print(f"Warning: Could not initialize AI model: {e}")
            print("Please set API keys in .env file")

    def _initialize_model(self):
        """Initialize the language model based on configuration."""
        try:
            # Check if API keys are actually configured (not just placeholder text)
            if self.model.startswith("gpt"):
                if not config.OPENAI_API_KEY or config.OPENAI_API_KEY == "your_openai_api_key_here":
                    raise ValueError("OPENAI_API_KEY not configured - using demo mode")
                return OpenAI(
                    temperature=0,
                    model_name=self.model,
                    openai_api_key=config.OPENAI_API_KEY,
                    max_tokens=self.max_tokens,
                )
            elif self.model.startswith("claude"):
                if not config.CLAUDE_API_KEY or config.CLAUDE_API_KEY == "your_claude_api_key_here":
                    raise ValueError("CLAUDE_API_KEY not configured - using demo mode")
                return Anthropic(
                    temperature=0,
                    model_name=self.model,
                    anthropic_api_key=config.CLAUDE_API_KEY,
                    max_tokens=self.max_tokens,
                )
            else:
                raise ValueError(f"Unsupported model: {self.model}")
        except Exception as e:
            raise Exception(f"Failed to initialize model: {str(e)}")

    def analyze_code(self, code: str, language: str) -> Dict:
        """
        Analyze code for bugs, security issues, and improvements.
        
        Args:
            code: Source code to analyze
            language: Programming language
            
        Returns:
            Dictionary with analysis results
        """
        if not self.llm:
            # Demo mode - return language-specific analysis without API keys
            issues = []
            suggestions = []
            
            # Language-specific pattern detection
            if language.lower() == "cpp":
                if "std::endl" in code:
                    issues.append({
                        "severity": "info",
                        "line_number": None,
                        "issue_type": "performance",
                        "description": "Using std::endl causes buffer flush which is slower than '\\n'",
                        "explanation": "std::endl flushes the buffer after every line. For better performance, use '\\n' instead."
                    })
                if "using namespace std" in code:
                    issues.append({
                        "severity": "warning",
                        "line_number": None,
                        "issue_type": "style",
                        "description": "Avoid 'using namespace std'",
                        "explanation": "Using the entire std namespace can cause naming conflicts. Use explicit std:: prefixes instead."
                    })
                    
            elif language.lower() == "python":
                if "import *" in code:
                    issues.append({
                        "severity": "warning",
                        "line_number": None,
                        "issue_type": "style",
                        "description": "Avoid wildcard imports (import *)",
                        "explanation": "Wildcard imports make code less readable and can cause naming conflicts."
                    })
                if "== None" in code:
                    issues.append({
                        "severity": "info",
                        "line_number": None,
                        "issue_type": "style",
                        "description": "Use 'is None' instead of '== None'",
                        "explanation": "In Python, use 'is None' for None comparisons as it's the idiomatic way."
                    })
                    
            elif language.lower() == "javascript":
                if "var " in code:
                    issues.append({
                        "severity": "warning",
                        "line_number": None,
                        "issue_type": "style",
                        "description": "Use 'let' or 'const' instead of 'var'",
                        "explanation": "'var' has confusing scope rules. Use 'const' by default, 'let' if reassignment is needed."
                    })
                if " == " in code and " === " not in code:
                    issues.append({
                        "severity": "warning",
                        "line_number": None,
                        "issue_type": "bug",
                        "description": "Use '===' instead of '=='",
                        "explanation": "'==' performs type coercion which can lead to unexpected results. Use '===' for strict equality."
                    })
            
            # If no specific issues found, provide a general demo message
            if not issues:
                issues.append({
                    "severity": "info",
                    "line_number": None,
                    "issue_type": "demo",
                    "description": "Demo mode active - add API keys for real AI-powered analysis",
                    "explanation": "This is a demonstration response. To get real AI-powered analysis with detailed code review, configure your API keys in the .env file and restart the server."
                })
            
            return {
                "is_valid_code": True,
                "issues": issues,
                "improved_code": code,
                "summary": f"Demo analysis for {language.lower()} code. Configure API keys for real AI-powered review.",
                "suggestions": [
                    "Get an OpenAI API key from https://platform.openai.com/account/api-keys",
                    "Or get a Claude API key from https://console.anthropic.com/",
                    "Add the key to backend/.env file",
                    "Restart the backend server for full AI analysis"
                ]
            }

        prompt_template = PromptTemplate(
            input_variables=["code", "language"],
            template="""Analyze the following {language} code for bugs, security issues, and code quality problems.

Code:
```{language}
{code}
```

Provide your analysis in the following JSON format:
{{
    "is_valid_code": true/false,
    "issues": [
        {{
            "severity": "critical/warning/info",
            "line_number": number or null,
            "issue_type": "bug/security/performance/style/logic",
            "description": "brief description",
            "explanation": "detailed explanation"
        }}
    ],
    "improved_code": "corrected code",
    "summary": "overall summary",
    "suggestions": ["suggestion 1", "suggestion 2"]
}}

Be thorough and specific. Focus on actual bugs and issues, not style preferences."""
        )

        chain = LLMChain(llm=self.llm, prompt=prompt_template)

        try:
            response = chain.run(code=code, language=language)
            # Parse JSON response
            result = self._parse_json_response(response)
            return result
        except Exception as e:
            return {
                "is_valid_code": True,
                "issues": [
                    {
                        "severity": "info",
                        "line_number": None,
                        "issue_type": "error",
                        "description": "Analysis failed",
                        "explanation": str(e)
                    }
                ],
                "improved_code": code,
                "summary": "Unable to analyze code",
                "suggestions": []
            }

    def _parse_json_response(self, response: str) -> Dict:
        """Parse JSON response from AI model."""
        try:
            # Try to extract JSON from response
            start = response.find("{")
            end = response.rfind("}") + 1
            if start != -1 and end > start:
                json_str = response[start:end]
                return json.loads(json_str)
        except json.JSONDecodeError:
            pass

        # Fallback response if parsing fails
        return {
            "is_valid_code": True,
            "issues": [],
            "improved_code": response,
            "summary": "Analysis completed",
            "suggestions": []
        }

    def explain_issue(self, code: str, issue: str, language: str) -> str:
        """
        Provide detailed explanation for a specific issue.
        
        Args:
            code: Source code
            issue: Issue description
            language: Programming language
            
        Returns:
            Detailed explanation
        """
        prompt_template = PromptTemplate(
            input_variables=["code", "issue", "language"],
            template="""Explain the following {language} code issue in detail:

Code:
```{language}
{code}
```

Issue: {issue}

Provide:
1. What is wrong
2. Why it's a problem
3. How to fix it
4. Best practices to avoid this issue"""
        )

        chain = LLMChain(llm=self.llm, prompt=prompt_template)
        explanation = chain.run(code=code, issue=issue, language=language)
        return explanation

    def suggest_improvements(self, code: str, language: str) -> str:
        """
        Suggest code improvements and optimizations.
        
        Args:
            code: Source code
            language: Programming language
            
        Returns:
            Improved code with explanations
        """
        prompt_template = PromptTemplate(
            input_variables=["code", "language"],
            template="""Improve the following {language} code:

```{language}
{code}
```

Provide:
1. Optimized code
2. Explanation of improvements
3. Performance benefits
4. Code quality improvements

Focus on actual improvements, not just style changes."""
        )

        chain = LLMChain(llm=self.llm, prompt=prompt_template)
        improvements = chain.run(code=code, language=language)
        return improvements
