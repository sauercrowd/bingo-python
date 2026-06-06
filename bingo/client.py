from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Mapping

from bingo.resources.functions import FunctionsResource


@dataclass(frozen=True)
class ClientConfig:
    api_url: str
    headers: Mapping[str, str]
    timeout_ms: int | None


class Client:
    """Synchronous Bingo API client.

    Args:
        base_url: Bingo host URL, for example ``https://bingo.example.com``. Defaults to ``BINGO_BASE_URL`` or ``https://chronote.net``.
        token: Optional JWT or API token. Defaults to ``BINGO_API_TOKEN`` and is sent as ``Authorization: Bearer <token>``.
        headers: Additional headers sent on every request.
        timeout_ms: Optional default request timeout in milliseconds.
    """

    def __init__(
        self,
        base_url: str | None = None,
        *,
        token: str | None = None,
        headers: Mapping[str, str] | None = None,
        timeout_ms: int | None = None,
    ) -> None:
        if base_url is None:
            base_url = os.environ.get("BINGO_BASE_URL", "https://chronote.net")
        if token is None:
            token = os.environ.get("BINGO_API_TOKEN")

        api_url = base_url.rstrip("/")
        if not api_url.endswith("/api"):
            api_url = f"{api_url}/api"

        default_headers: dict[str, str] = dict(headers or {})
        if token is not None:
            default_headers.setdefault("Authorization", f"Bearer {token}")

        self.config = ClientConfig(
            api_url=api_url,
            headers=default_headers,
            timeout_ms=timeout_ms,
        )

        self.functions = FunctionsResource(self.config)
