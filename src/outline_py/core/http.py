from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from typing import Any, Self, TypeVar

import httpx
from pydantic import BaseModel

from outline_py.core.errors import (
    OutlineAPIError,
    OutlineAuthenticationError,
    OutlineNotFoundError,
    OutlinePermissionError,
    OutlineRateLimitError,
    OutlineValidationError,
)

DEFAULT_BASE_URL = "https://app.getoutline.com/api"
DEFAULT_TIMEOUT = 30.0
ModelT = TypeVar("ModelT", bound=BaseModel)


def drop_none(values: Mapping[str, object | None]) -> dict[str, object]:
    return {key: value for key, value in values.items() if value is not None}


class BaseAPI:
    def __init__(self, client: OutlineClient) -> None:
        self._client = client

    def _post(
        self,
        method_name: str,
        response_model: type[ModelT],
        *,
        payload: Mapping[str, object] | None = None,
    ) -> ModelT:
        return self._client._post(method_name, response_model, payload=payload)


class OutlineClient:
    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        transport: httpx.BaseTransport | None = None,
        client: httpx.Client | None = None,
    ) -> None:
        self._owns_client = client is None
        if client is None:
            headers = {
                "accept": "application/json",
                "content-type": "application/json",
            }
            if api_key:
                headers["authorization"] = f"Bearer {api_key}"
            self._http_client = httpx.Client(
                base_url=base_url.rstrip("/"),
                timeout=timeout,
                headers=headers,
                transport=transport,
            )
        else:
            self._http_client = client

        from outline_py.api.attachments import AttachmentsAPI
        from outline_py.api.auth import AuthAPI
        from outline_py.api.collections import CollectionsAPI
        from outline_py.api.comments import CommentsAPI
        from outline_py.api.data_attributes import DataAttributesAPI
        from outline_py.api.documents import DocumentsAPI
        from outline_py.api.events import EventsAPI
        from outline_py.api.file_operations import FileOperationsAPI
        from outline_py.api.groups import GroupsAPI
        from outline_py.api.oauth import OAuthAuthenticationsAPI, OAuthClientsAPI
        from outline_py.api.revisions import RevisionsAPI
        from outline_py.api.shares import SharesAPI
        from outline_py.api.stars import StarsAPI
        from outline_py.api.templates import TemplatesAPI
        from outline_py.api.users import UsersAPI
        from outline_py.api.views import ViewsAPI

        self.auth = AuthAPI(self)
        self.attachments = AttachmentsAPI(self)
        self.comments = CommentsAPI(self)
        self.collections = CollectionsAPI(self)
        self.data_attributes = DataAttributesAPI(self)
        self.documents = DocumentsAPI(self)
        self.events = EventsAPI(self)
        self.file_operations = FileOperationsAPI(self)
        self.groups = GroupsAPI(self)
        self.oauth_authentications = OAuthAuthenticationsAPI(self)
        self.oauth_clients = OAuthClientsAPI(self)
        self.revisions = RevisionsAPI(self)
        self.shares = SharesAPI(self)
        self.stars = StarsAPI(self)
        self.users = UsersAPI(self)
        self.templates = TemplatesAPI(self)
        self.views = ViewsAPI(self)

    def close(self) -> None:
        if self._owns_client:
            self._http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
        self.close()

    def _post(
        self,
        method_name: str,
        response_model: type[ModelT],
        *,
        payload: Mapping[str, object] | None = None,
    ) -> ModelT:
        response = self._http_client.post(method_name, json=payload or {})
        return self._parse_response(response, response_model)

    def _parse_response(self, response: httpx.Response, response_model: type[ModelT]) -> ModelT:
        body: dict[str, Any]
        try:
            body = response.json()
        except ValueError:
            body = {}

        if response.status_code >= 400 or body.get("ok") is False:
            message = (
                body.get("message")
                or body.get("error")
                or f"Outline API error: {response.status_code}"
            )
            error = body.get("error")
            exc_kwargs = {
                "message": message,
                "status_code": response.status_code,
                "error": error,
                "response_data": body,
            }
            if response.status_code == 400:
                raise OutlineValidationError(**exc_kwargs)
            if response.status_code == 401:
                raise OutlineAuthenticationError(**exc_kwargs)
            if response.status_code == 403:
                raise OutlinePermissionError(**exc_kwargs)
            if response.status_code == 404:
                raise OutlineNotFoundError(**exc_kwargs)
            if response.status_code == 429:
                retry_after = response.headers.get("Retry-After")
                raise OutlineRateLimitError(
                    **exc_kwargs,
                    retry_after=int(retry_after) if retry_after and retry_after.isdigit() else None,
                )
            raise OutlineAPIError(**exc_kwargs)

        return response_model.model_validate(body)


def document_file(path: str | Path) -> tuple[str, bytes]:
    file_path = Path(path)
    return file_path.name, file_path.read_bytes()
