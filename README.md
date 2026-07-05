# CodeBuddy AI - Multi-Model AI Development Assistant

CodeBuddy AI is a FastAPI-based AI coding assistant that generates Python code from natural language prompts, explains existing code, reviews code quality, and attaches relevant open-source GitHub repository references.

## Features

- Generate executable Python code from natural language prompts
- Return structured JSON with title, code, documentation, example usage, and explanation
- Explain existing code through `/explain`
- Review code through `/review`
- Search public GitHub repositories and show reference projects by stars
- Clean frontend with prompt examples, generated code editor, loader, error handling, and code download
- Environment-based API key configuration using `.env`

## Tech Stack

**Frontend:** HTML, CSS, JavaScript  
**Backend:** FastAPI, Pydantic, Uvicorn  
**AI Integration:** LangChain `ChatOpenAI`, TCS GenAI Lab-compatible endpoint  
**Models:** DeepSeek-V3 for generation, DeepSeek-R1 for review  
**External API:** GitHub Search API

## Project Structure

```text
codebuddy-ai-dev-assistant/
├── backend/
│   ├── app.py
│   ├── generator.py
│   ├── github_service.py
│   ├── prompts.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── docs/
│   └── PROJECT_REPORT.md
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/codebuddy-ai-dev-assistant.git
cd codebuddy-ai-dev-assistant
```

### 2. Create and activate virtual environment

```bash
cd backend
python -m venv .venv
```

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
copy .env.example .env
```

On macOS/Linux:

```bash
cp .env.example .env
```

Now open `.env` and add your real API key:

```env
GENAI_API_KEY=your_actual_api_key_here
```

Do not commit `.env` to GitHub.

### 5. Run backend

```bash
uvicorn app:app --reload
```

Backend will run at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Run frontend

Open `frontend/index.html` directly in your browser, or use VS Code Live Server.

## API Endpoints

### Generate Code

```http
POST /generate
```

Request:

```json
{
  "prompt": "Create a FastAPI CRUD API for managing books"
}
```

Response:

```json
{
  "title": "Book Management API",
  "code": "...",
  "documentation": "...",
  "example_usage": "...",
  "explanation": "...",
  "references": []
}
```

### Explain Code

```http
POST /explain
```

### Review Code

```http
POST /review
```

## Notes

- The `.env.example` file is safe to commit.
- Your real `.env` file is ignored by Git.
- If GitHub API calls fail due to corporate SSL settings, set `GITHUB_VERIFY_SSL=false` locally.
- If the GenAI endpoint has SSL issues in your local environment, set `GENAI_SSL_VERIFY=false` locally.

## Resume Bullet

**CodeBuddy AI | FastAPI, LangChain, DeepSeek, JavaScript, GitHub API**  
Built a multi-model AI development assistant that generates Python code, documentation, examples, and explanations from natural language prompts using DeepSeek models, with FastAPI backend APIs and GitHub repository reference discovery.
