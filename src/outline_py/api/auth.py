from __future__ import annotations

from outline_py.core.http import BaseAPI
from outline_py.models import ApiResponse, Auth, AuthConfig


class AuthAPI(BaseAPI):
    def info(self) -> ApiResponse[Auth]:
        return self._post("auth.info", ApiResponse[Auth])

    def config(self) -> ApiResponse[AuthConfig]:
        return self._post("auth.config", ApiResponse[AuthConfig])
