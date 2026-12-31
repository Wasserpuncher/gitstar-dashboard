"""GitHub API Client for fetching GitHub data."""

import os
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from functools import lru_cache


class GitHubClient:
    """GitHub API v3 Client with caching support."""

    BASE_URL = "https://api.github.com"

    def __init__(self, token: Optional[str] = None):
        self.token = token or os.getenv("GITHUB_TOKEN")
        self.session = requests.Session()

        if self.token:
            self.session.headers.update({
                "Authorization": f"token {self.token}",
                "Accept": "application/vnd.github.v3+json"
            })
        else:
            self.session.headers.update({
                "Accept": "application/vnd.github.v3+json"
            })

    def _get(self, endpoint: str, params: Optional[Dict] = None) -> Dict:
        """Make GET request to GitHub API."""
        url = f"{self.BASE_URL}{endpoint}"
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"GitHub API Error: {str(e)}")

    def get_user(self, username: str) -> Dict:
        """Get user profile information."""
        return self._get(f"/users/{username}")

    def get_user_repos(self, username: str, sort: str = "stars") -> List[Dict]:
        """Fetch all pages, ranking by stars locally when requested."""
        repos = []
        page = 1
        while True:
            response = self._get(
                f"/users/{username}/repos",
                params={
                    "sort": "full_name" if sort == "stars" else sort,
                    "per_page": 100,
                    "page": page,
                    "type": "owner"
                }
            )
            repos.extend(response)
            if len(response) < 100:
                break
            page += 1
        if sort == "stars":
            repos.sort(key=lambda repo: repo.get("stargazers_count", 0), reverse=True)
        return repos

    def get_user_events(self, username: str) -> List[Dict]:
        """Get user's public events."""
        return self._get(f"/users/{username}/events/public", params={"per_page": 100})

    def get_repo(self, owner: str, repo: str) -> Dict:
        """Get repository information"""
        return self._get(f"/repos/{owner}/{repo}")

    def get_repo_languages(self, owner: str, repo: str) -> Dict:
        """Get programming languages used in repository"""
        return self._get(f"/repos/{owner}/{repo}/languages")

    def get_trending_repos(self, language: str = "", since: str = "weekly") -> List[Dict]:
        """Get trending repositories"""
        # Note: GitHub API doesn't have direct trending endpoint
        # We'll use search with high stars and recent updates
        query = f"sort:stars stars:>1000"
        if language:
            query += f" language:{language}"

        response = self._get(
            "/search/repositories",
            params={
                "q": query,
                "sort": "stars",
                "order": "desc",
                "per_page": 20
            }
        )
        return response.get("items", [])

    def get_user_contributions_count(self, username: str) -> int:
        """Get total contributions count"""
        user = self.get_user(username)
        return user.get("public_repos", 0)

    def search_users(self, query: str) -> List[Dict]:
        """Search for users"""
        response = self._get(
            "/search/users",
            params={"q": query, "per_page": 10}
        )
        return response.get("items", [])

    def get_rate_limit(self) -> Dict:
        """Get current rate limit status"""
        return self._get("/rate_limit")

    def compare_users(self, username1: str, username2: str) -> tuple:
        """Compare two users"""
        return self.get_user(username1), self.get_user(username2)
