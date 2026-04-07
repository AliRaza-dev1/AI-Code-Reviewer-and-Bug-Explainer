"""
Language detection module for identifying programming languages in code.
"""
import re
from typing import Tuple


class LanguageDetector:
    """Detects programming language from source code."""

    # Language-specific keywords and patterns
    LANGUAGE_PATTERNS = {
        "python": [
            r"^\\s*(def|class|import|from|if __name__|for|while|try|except)",
            r"(print|len|range|enumerate)\s*\(",
            r"^\\s*[a-zA-Z_][a-zA-Z0-9_]*\s*=",
            r"\.append\(|\.extend\(|\.pop\(",
            r":\s*$",  # Python's colon indentation
        ],
        "javascript": [
            r"(function|const|let|var)\s+\w+\s*=",
            r"console\.(log|error|warn)\(",
            r"(async|await)\s+",
            r"=>",  # Arrow function
            r"this\.",
            r"\\.then\(|\\.catch\(",
        ],
        "java": [
            r"(public|private|protected)\s+(static\s+)?(class|void|int|String)",
            r"import\s+java\.",
            r"new\s+\w+\(",
            r"@Override",
            r"System\.out\.println\(",
        ],
        "cpp": [
            r"#include\s*[<\"]",
            r"(int|void|double|char)\s+\w+\s*\(",
            r"std::",
            r"using namespace",
            r"cout\s*<<|cin\s*>>",
        ],
        "c": [
            r"#include\s*[<\"]",
            r"(int|void|float|char)\s+\w+\s*\(",
            r"printf|scanf",
            r"malloc|free",
            r"struct\s+\w+",
        ],
    }

    LANGUAGE_KEYWORDS = {
        "python": [
            "def", "class", "import", "from", "if", "else", "elif", "for", "while",
            "try", "except", "finally", "with", "return", "yield", "lambda", "pass",
            "False", "True", "None", "and", "or", "not", "in", "is"
        ],
        "javascript": [
            "function", "const", "let", "var", "if", "else", "for", "while", "return",
            "typeof", "instanceof", "try", "catch", "finally", "async", "await", "class",
            "extends", "import", "export", "default", "new", "this", "super"
        ],
        "java": [
            "public", "private", "protected", "static", "final", "abstract", "class",
            "interface", "extends", "implements", "new", "return", "import", "package",
            "void", "int", "String", "boolean", "double", "float", "if", "else", "for",
            "while", "try", "catch", "finally", "throw", "throws"
        ],
        "cpp": [
            "include", "namespace", "class", "struct", "public", "private", "protected",
            "int", "void", "double", "float", "char", "auto", "const", "static", "if",
            "else", "for", "while", "new", "delete", "nullptr", "true", "false"
        ],
        "c": [
            "include", "define", "int", "void", "float", "double", "char", "struct",
            "union", "enum", "if", "else", "for", "while", "return", "printf", "scanf",
            "malloc", "free", "sizeof", "typedef", "static"
        ],
    }

    @classmethod
    def detect_language(cls, code: str) -> Tuple[str, float]:
        """
        Detect programming language from code.
        
        Args:
            code: Source code string
            
        Returns:
            Tuple of (detected_language, confidence_score)
        """
        if not code or not code.strip():
            return "unknown", 0.0

        scores = {lang: 0 for lang in cls.LANGUAGE_PATTERNS.keys()}

        # Check for patterns
        for language, patterns in cls.LANGUAGE_PATTERNS.items():
            for pattern in patterns:
                matches = len(re.findall(pattern, code, re.MULTILINE | re.IGNORECASE))
                scores[language] += matches

        # Check for keywords
        code_lower = code.lower()
        for language, keywords in cls.LANGUAGE_KEYWORDS.items():
            for keyword in keywords:
                if re.search(r"\b" + keyword + r"\b", code_lower):
                    scores[language] += 1

        # Check for file extension hints in comments
        extension_patterns = {
            "python": r"\.py\b",
            "javascript": r"\.(js|jsx|ts|tsx)\b",
            "java": r"\.java\b",
            "cpp": r"\.(cpp|cc|cxx|hpp)\b",
            "c": r"\.c\b|\\.h\b",
        }

        for language, ext_pattern in extension_patterns.items():
            if re.search(f"({ext_pattern}|{language})", code, re.IGNORECASE):
                scores[language] += 5

        # Find the language with highest score
        max_score = max(scores.values())

        if max_score == 0:
            return "unknown", 0.0

        detected_language = max(scores, key=scores.get)
        confidence = min(max_score / (max_score + 5), 1.0)

        return detected_language, confidence

    @classmethod
    def get_file_extensions(cls, language: str) -> list:
        """Get file extensions for a language."""
        from config import LANGUAGE_EXTENSIONS
        return LANGUAGE_EXTENSIONS.get(language.lower(), [])
