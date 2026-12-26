"""Keyword-based resource tagger (runs offline, no API key).

To use an AI model later, keep the same function signature and replace the body.
"""
import re

KEYWORDS = {
    "python": ["python", "django", "flask", "pip"],
    "web": ["html", "css", "django", "web", "javascript", "api"],
    "javascript": ["javascript", "js", "node", "react"],
    "database": ["sql", "sqlite", "database", "query", "models"],
    "dsa": ["array", "arrays", "stack", "queue", "tree", "graph", "sorting", "algorithm", "algorithms"],
    "ai": ["ai", "machine learning", "neural", "model training"],
    "beginner": ["tutorial", "introduction", "basics", "beginner", "getting started"],
    "reference": ["reference", "documentation", "docs", "guide"],
}


def suggest_tags(text):
    text = text.lower()
    return [
        tag for tag, words in KEYWORDS.items()
        if any(re.search(rf"\b{re.escape(word)}\b", text) for word in words)
    ]
