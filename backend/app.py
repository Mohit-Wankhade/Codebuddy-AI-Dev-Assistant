import os
from typing import List

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from generator import generate_code, explain_existing_code, review_code


def get_allowed_origins() -> List[str]:
    raw_origins = os.getenv("CORS_ALLOWED_ORIGINS", "*")
    return [origin.strip() for origin in raw_origins.split(",") if origin.strip()]


app = FastAPI(
    title="CodeBuddy AI",
    description="Multi-model AI development assistant for code generation, explanation, review, and GitHub reference discovery.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_allowed_origins(),
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PromptRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="Natural language coding request")


class ExplainRequest(BaseModel):
    code: str = Field(..., min_length=1, description="Code to explain")


class ReviewRequest(BaseModel):
    code: str = Field(..., min_length=1, description="Code to review")


@app.get("/")
def home():
    return {
        "status": "running",
        "project": "CodeBuddy AI",
        "docs": "/docs",
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/generate")
def generate(request: PromptRequest):
    return generate_code(request.prompt)


@app.post("/explain")
def explain(request: ExplainRequest):
    return explain_existing_code(request.code)


@app.post("/review")
def review(request: ReviewRequest):
    return review_code(request.code)
