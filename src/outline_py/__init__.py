from __future__ import annotations

from outline_py.client import (
    DEFAULT_BASE_URL,
    DEFAULT_TIMEOUT,
    AsyncOutlineClient,
    OutlineAPIError,
    OutlineAuthenticationError,
    OutlineClient,
    OutlineNotFoundError,
    OutlinePermissionError,
    OutlineRateLimitError,
    OutlineValidationError,
)

__all__ = [
    "AsyncOutlineClient",
    "DEFAULT_BASE_URL",
    "DEFAULT_TIMEOUT",
    "OutlineAPIError",
    "OutlineAuthenticationError",
    "OutlineClient",
    "OutlineNotFoundError",
    "OutlinePermissionError",
    "OutlineRateLimitError",
    "OutlineValidationError",
    "__version__",
]

__version__ = "0.1.2"
