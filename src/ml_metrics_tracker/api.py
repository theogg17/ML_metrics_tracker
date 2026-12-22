"""Small official-API adapter. No scraping or undocumented bypasses."""
from __future__ import annotations

import time
from typing import Any
import requests

BASE_URL = "https://api.mercadolibre.com"


class MeliAPIError(RuntimeError):
    pass


class MeliClient:
    def __init__(self, access_token: str, timeout: float = 15, session: requests.Session | None = None):
        if not access_token:
            raise ValueError("MELI_ACCESS_TOKEN is required for official API calls")
        self.token = access_token
        self.timeout = timeout
        self.session = session or requests.Session()

    def get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        if not path.startswith("/") or path.startswith("//"):
            raise ValueError("API path must start with exactly one slash")
        url = BASE_URL + path
        headers = {"Authorization": f"Bearer {self.token}", "Accept": "application/json"}
        for attempt in range(3):
            try:
                response = self.session.get(url, headers=headers, params=params, timeout=self.timeout)
            except requests.RequestException as exc:
                if attempt < 2:
                    time.sleep(2 ** attempt)
                    continue
                raise MeliAPIError("Network error reaching Mercado Libre API") from exc
            if response.status_code in (429, 500, 502, 503, 504) and attempt < 2:
                retry_after = response.headers.get("Retry-After", "")
                try:
                    delay = min(float(retry_after), 30) if retry_after else 2 ** attempt
                except ValueError:
                    delay = 2 ** attempt
                time.sleep(max(0, delay))
                continue
            if not response.ok:
                raise MeliAPIError(f"Mercado Libre HTTP {response.status_code} at {path}; check API permissions, quota and request")
            try:
                return response.json()
            except ValueError as exc:
                raise MeliAPIError(f"Non-JSON response at {path}") from exc
        raise MeliAPIError(f"API retries exhausted at {path}")

    def search(self, query: str, limit: int = 20) -> dict[str, Any]:
        if not query.strip():
            raise ValueError("query must not be empty")
        if not 1 <= limit <= 50:
            raise ValueError("limit must be between 1 and 50")
        data = self.get("/sites/MLU/search", {"q": query, "limit": limit})
        if not isinstance(data, dict) or not isinstance(data.get("results"), list):
            raise MeliAPIError("Unexpected search response structure")
        return data

    def item(self, item_id: str) -> dict[str, Any]:
        if not item_id.startswith("MLU") or not item_id[3:].isdigit():
            raise ValueError("Expected an MLU listing ID")
        data = self.get(f"/items/{item_id}")
        if not isinstance(data, dict):
            raise MeliAPIError("Unexpected item response structure")
        return data

    def trends(self, category_id: str | None = None) -> Any:
        if category_id and (not category_id.startswith("MLU") or not category_id[3:].isdigit()):
            raise ValueError("Expected an MLU category ID")
        return self.get("/trends/MLU" + (f"/{category_id}" if category_id else ""))
