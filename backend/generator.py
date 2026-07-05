import json
import os
from typing import Any, Dict

import httpx
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from github_service import search_github_repositories
from prompts import SYSTEM_PROMPT


load_dotenv()


FALSE_VALUES = {"0", "false", "no", "off"}


def env_flag(name: str, default: str = "true") -> bool:
    return os.getenv(name, default).strip().lower() not in FALSE_VALUES


def get_llm(task: str = "generation") -> ChatOpenAI:
    """Create the chat model lazily so the app can start even before .env is configured."""
    api_key = os.getenv("GENAI_API_KEY")
    if not api_key:
        raise RuntimeError("GENAI_API_KEY is missing. Create backend/.env using backend/.env.example.")

    base_url = os.getenv("GENAI_BASE_URL", "https://genailab.tcs.in")
    model_env = "REVIEW_MODEL" if task == "review" else "GENERATION_MODEL"
    default_model = (
        "azure_ai/genailab-maas-DeepSeek-R1"
        if task == "review"
        else "azure_ai/genailab-maas-DeepSeek-V3-0324"
    )
    model = os.getenv(model_env, default_model)
    temperature = 0.1 if task == "review" else 0.2

    http_client = httpx.Client(verify=env_flag("GENAI_SSL_VERIFY", "false"))

    return ChatOpenAI(
        base_url=base_url,
        model=model,
        api_key=api_key,
        http_client=http_client,
        temperature=temperature,
    )


def clean_json(text: str) -> str:
    """Remove markdown fences and extract the JSON object if the LLM adds extra text."""
    cleaned = text.replace("```json", "").replace("```", "").strip()
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start != -1 and end != -1 and end > start:
        return cleaned[start : end + 1]
    return cleaned


def safe_json_loads(text: str) -> Dict[str, Any]:
    try:
        return json.loads(clean_json(text))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Model did not return valid JSON: {exc}") from exc


def normalize_generation_result(result: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "title": result.get("title", "Generated Python Project"),
        "code": result.get("code", ""),
        "documentation": result.get("documentation", ""),
        "example_usage": result.get("example_usage", ""),
        "explanation": result.get("explanation", ""),
        "references": result.get("references", []),
    }


def generate_code(user_prompt: str) -> Dict[str, Any]:
    try:
        prompt = f"""
{SYSTEM_PROMPT}

User Request:
{user_prompt}
""".strip()

        response = get_llm("generation").invoke(prompt)
        result = safe_json_loads(response.content)
        result["references"] = search_github_repositories(user_prompt)
        return normalize_generation_result(result)

    except Exception as exc:
        return {
            "title": "Generation Error",
            "code": str(exc),
            "documentation": "",
            "example_usage": "",
            "explanation": "",
            "references": [],
        }


def explain_existing_code(code: str) -> Dict[str, Any]:
    try:
        prompt = f"""
Explain the following Python code.

Return ONLY valid JSON in this format:
{{
  "explanation": ""
}}

Code:
{code}
""".strip()

        response = get_llm("generation").invoke(prompt)
        return safe_json_loads(response.content)

    except Exception as exc:
        return {"explanation": str(exc)}


def review_code(code: str) -> Dict[str, Any]:
    try:
        prompt = f"""
You are a senior software architect.

Review the following code.

Return ONLY valid JSON in this format:
{{
  "review": "",
  "improvements": []
}}

Code:
{code}
""".strip()

        response = get_llm("review").invoke(prompt)
        return safe_json_loads(response.content)

    except Exception as exc:
        return {"review": str(exc), "improvements": []}
