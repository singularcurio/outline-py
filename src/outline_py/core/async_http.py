from __future__ import annotations

import inspect
from collections.abc import Mapping
from functools import wraps
from typing import Any, Self, TypeVar

import httpx
from pydantic import BaseModel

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
from outline_py.core.errors import (
    OutlineAPIError,
    OutlineAuthenticationError,
    OutlineNotFoundError,
    OutlinePermissionError,
    OutlineRateLimitError,
    OutlineValidationError,
)
from outline_py.core.http import DEFAULT_BASE_URL, DEFAULT_TIMEOUT

ModelT = TypeVar("ModelT", bound=BaseModel)


class AsyncBaseAPI:
    def __init__(self, client: AsyncOutlineClient) -> None:
        self._client = client

    async def _post(
        self,
        method_name: str,
        response_model: type[ModelT],
        *,
        payload: Mapping[str, object] | None = None,
    ) -> ModelT:
        return await self._client._post(method_name, response_model, payload=payload)


def _create_async_api_class(name: str, sync_api_class: type[object]) -> type[AsyncBaseAPI]:
    namespace: dict[str, object] = {}

    for attr_name, attr_value in sync_api_class.__dict__.items():
        if attr_name.startswith("_") or not callable(attr_value):
            continue

        @wraps(attr_value)
        async def async_method(
            self: AsyncBaseAPI,
            *args: object,
            __func: object = attr_value,
            **kwargs: object,
        ) -> object:
            result = __func(self, *args, **kwargs)
            if inspect.isawaitable(result):
                return await result
            return result

        namespace[attr_name] = async_method

    return type(name, (AsyncBaseAPI,), namespace)


AsyncAttachmentsAPI = _create_async_api_class("AsyncAttachmentsAPI", AttachmentsAPI)
AsyncAuthAPI = _create_async_api_class("AsyncAuthAPI", AuthAPI)
AsyncCollectionsAPI = _create_async_api_class("AsyncCollectionsAPI", CollectionsAPI)
AsyncCommentsAPI = _create_async_api_class("AsyncCommentsAPI", CommentsAPI)
AsyncDataAttributesAPI = _create_async_api_class("AsyncDataAttributesAPI", DataAttributesAPI)
AsyncDocumentsAPI = _create_async_api_class("AsyncDocumentsAPI", DocumentsAPI)
AsyncEventsAPI = _create_async_api_class("AsyncEventsAPI", EventsAPI)
AsyncFileOperationsAPI = _create_async_api_class("AsyncFileOperationsAPI", FileOperationsAPI)
AsyncGroupsAPI = _create_async_api_class("AsyncGroupsAPI", GroupsAPI)
AsyncOAuthAuthenticationsAPI = _create_async_api_class(
    "AsyncOAuthAuthenticationsAPI",
    OAuthAuthenticationsAPI,
)
AsyncOAuthClientsAPI = _create_async_api_class("AsyncOAuthClientsAPI", OAuthClientsAPI)
AsyncRevisionsAPI = _create_async_api_class("AsyncRevisionsAPI", RevisionsAPI)
AsyncSharesAPI = _create_async_api_class("AsyncSharesAPI", SharesAPI)
AsyncStarsAPI = _create_async_api_class("AsyncStarsAPI", StarsAPI)
AsyncTemplatesAPI = _create_async_api_class("AsyncTemplatesAPI", TemplatesAPI)
AsyncUsersAPI = _create_async_api_class("AsyncUsersAPI", UsersAPI)
AsyncViewsAPI = _create_async_api_class("AsyncViewsAPI", ViewsAPI)


class AsyncOutlineClient:
    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        transport: httpx.AsyncBaseTransport | None = None,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        self._owns_client = client is None
        if client is None:
            headers = {
                "accept": "application/json",
                "content-type": "application/json",
            }
            if api_key:
                headers["authorization"] = f"Bearer {api_key}"
            self._http_client = httpx.AsyncClient(
                base_url=base_url.rstrip("/"),
                timeout=timeout,
                headers=headers,
                transport=transport,
            )
        else:
            self._http_client = client

        self.auth = AsyncAuthAPI(self)
        self.attachments = AsyncAttachmentsAPI(self)
        self.comments = AsyncCommentsAPI(self)
        self.collections = AsyncCollectionsAPI(self)
        self.data_attributes = AsyncDataAttributesAPI(self)
        self.documents = AsyncDocumentsAPI(self)
        self.events = AsyncEventsAPI(self)
        self.file_operations = AsyncFileOperationsAPI(self)
        self.groups = AsyncGroupsAPI(self)
        self.oauth_authentications = AsyncOAuthAuthenticationsAPI(self)
        self.oauth_clients = AsyncOAuthClientsAPI(self)
        self.revisions = AsyncRevisionsAPI(self)
        self.shares = AsyncSharesAPI(self)
        self.stars = AsyncStarsAPI(self)
        self.users = AsyncUsersAPI(self)
        self.templates = AsyncTemplatesAPI(self)
        self.views = AsyncViewsAPI(self)

    async def aclose(self) -> None:
        if self._owns_client:
            await self._http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: object, exc: object, tb: object) -> None:
        await self.aclose()

    async def _post(
        self,
        method_name: str,
        response_model: type[ModelT],
        *,
        payload: Mapping[str, object] | None = None,
    ) -> ModelT:
        response = await self._http_client.post(method_name, json=payload or {})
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
