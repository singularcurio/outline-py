from __future__ import annotations

from typing import Any


class OutlineAPIError(Exception):
    def __init__(
        self,
        message: str,
        *,
        status_code: int,
        error: str | None = None,
        response_data: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.error = error
        self.response_data = response_data or {}


class OutlineAuthenticationError(OutlineAPIError):
    pass


class OutlinePermissionError(OutlineAPIError):
    pass


class OutlineNotFoundError(OutlineAPIError):
    pass


class OutlineValidationError(OutlineAPIError):
    pass


class OutlineRateLimitError(OutlineAPIError):
    def __init__(
        self,
        message: str,
        *,
        status_code: int,
        error: str | None = None,
        response_data: dict[str, Any] | None = None,
        retry_after: int | None = None,
    ) -> None:
        super().__init__(
            message,
            status_code=status_code,
            error=error,
            response_data=response_data,
        )
        self.retry_after = retry_after
