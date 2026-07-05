# CodeBuddy AI - Project Report

## Problem Statement

Developers often need quick help generating boilerplate code, understanding existing code, reviewing code quality, and finding reliable open-source references. CodeBuddy AI solves this by combining an AI coding assistant with GitHub repository search.

## Objective

The objective of this project is to build a web-based AI development assistant that accepts natural language prompts and returns executable Python code, documentation, example usage, explanation, and related GitHub references.

## System Architecture

```text
User Prompt
    ↓
HTML/CSS/JS Frontend
    ↓ REST API
FastAPI Backend
    ↓
LangChain ChatOpenAI Adapter
    ↓
GenAI Lab DeepSeek Models
    ↓
Structured JSON Response
    ↓
GitHub Search API References
    ↓
Frontend Display + Code Download
```

## Modules

### Frontend

- Accepts user prompts
- Provides example prompt buttons
- Displays generated code, documentation, usage, explanation, and GitHub references
- Allows downloading generated code as a `.py` file

### Backend

- `/generate`: generates code and metadata
- `/explain`: explains existing code
- `/review`: reviews code quality and suggests improvements
- Uses Pydantic request models for validation

### AI Layer

- Uses DeepSeek-V3 for code generation and explanation
- Uses DeepSeek-R1 for code review
- Uses a strict JSON prompt to keep API responses structured

### GitHub Intelligence

- Searches GitHub public repositories based on the user prompt
- Sorts repositories by stars
- Returns repository name, URL, stars, and description

## Key Improvements Made for GitHub Version

- Split mixed backend code into separate `app.py`, `generator.py`, `github_service.py`, and `prompts.py`
- Added `.env.example` instead of committing secrets
- Fixed frontend script filename mismatch
- Removed stray markdown characters from HTML
- Added `.gitignore`
- Added setup instructions and project documentation
- Added safer DOM rendering for GitHub reference cards

## Future Enhancements

- Add authentication
- Add conversation history
- Add streaming responses
- Add Monaco editor for better code display
- Add support for multiple languages
- Add deployment using Docker
- Add evaluation metrics for generated code quality
