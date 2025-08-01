"""Internal helpers for the VLEI Reporting API client."""

import httpx
from typing import Dict, Any, Optional

VLEI_REPORTING_BASE_URL = "https://test.gleif.org/vlei-reporting/api/v1"  # Placeholder

def _build_url(base_url: str, endpoint: str) -> str:
    """Construct a full URL from a base and an endpoint."""
    return f"{base_url}{endpoint}"

def _handle_response(response: httpx.Response) -> Dict[str, Any]:
    """Handle HTTP responses and return JSON or raise an error."""
    try:
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as exc:
        raise Exception(f"HTTP {exc.response.status_code}: {exc.response.text}") from exc
    except httpx.RequestError as exc:
        raise Exception(f"Request error: {exc!s}") from exc

def _request(endpoint: str, method: str = "POST", json: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Make a request to the VLEI Reporting API and return the JSON response."""
    url = _build_url(VLEI_REPORTING_BASE_URL, endpoint)
    with httpx.Client() as client:
        response = client.request(method, url, json=json)
        return _handle_response(response)
