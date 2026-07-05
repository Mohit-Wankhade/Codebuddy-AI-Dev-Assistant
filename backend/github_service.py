import os
from typing import Any, Dict, List

import requests


FALSE_VALUES = {"0", "false", "no", "off"}


def should_verify_ssl() -> bool:
    return os.getenv("GITHUB_VERIFY_SSL", "true").strip().lower() not in FALSE_VALUES


def search_github_repositories(query: str, limit: int = 5) -> List[Dict[str, Any]]:
    """Search public GitHub repositories and return top references by stars."""
    url = "https://api.github.com/search/repositories"
    params = {
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": limit,
    }

    headers = {"Accept": "application/vnd.github+json"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=10,
            verify=should_verify_ssl(),
        )
        response.raise_for_status()
        data = response.json()

        repositories = []
        for repo in data.get("items", []):
            repositories.append(
                {
                    "name": repo.get("full_name", "Unknown Repository"),
                    "url": repo.get("html_url", ""),
                    "stars": repo.get("stargazers_count", 0),
                    "description": repo.get("description") or "No description available.",
                }
            )
        return repositories

    except requests.RequestException as exc:
        print(f"GitHub search failed: {exc}")
        return []
