from __future__ import annotations

from collections.abc import Mapping
from typing import Self, TypeVar

import httpx
from pydantic import BaseModel

import outline_py.models as m
from outline_py.core.http import DEFAULT_BASE_URL, DEFAULT_TIMEOUT

ModelT = TypeVar("ModelT", bound=BaseModel)

class AsyncBaseAPI:
    def __init__(self, client: AsyncOutlineClient) -> None: ...
    async def _post(
        self,
        method_name: str,
        response_model: type[ModelT],
        *,
        payload: Mapping[str, object] | None = None,
    ) -> ModelT: ...

class AsyncAttachmentsAPI(AsyncBaseAPI):
    async def create(
        self,
        *,
        name: str,
        content_type: str,
        size: int,
        document_id: str | None = None,
    ) -> m.ApiResponse[m.AttachmentCreateData]: ...
    async def redirect(self, *, id: str) -> m.ApiResponse[None]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...

class AsyncAuthAPI(AsyncBaseAPI):
    async def info(self) -> m.ApiResponse[m.Auth]: ...
    async def config(self) -> m.ApiResponse[m.AuthConfig]: ...

class AsyncCollectionsAPI(AsyncBaseAPI):
    async def info(self, *, id: str) -> m.ApiResponse[m.Collection]: ...
    async def documents(self, *, id: str) -> m.ApiResponse[list[m.NavigationNode]]: ...
    async def list(
        self,
        *,
        query: str | None = None,
        status_filter: list[m.CollectionStatus] | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Collection]]: ...
    async def create(
        self,
        *,
        name: str,
        description: str | None = None,
        permission: m.Permission | None = None,
        icon: str | None = None,
        color: str | None = None,
        sharing: bool | None = None,
    ) -> m.ApiResponse[m.Collection]: ...
    async def update(
        self,
        *,
        id: str,
        name: str | None = None,
        description: str | None = None,
        permission: m.Permission | None = None,
        icon: str | None = None,
        color: str | None = None,
        sharing: bool | None = None,
    ) -> m.ApiResponse[m.Collection]: ...
    async def memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        permission: m.Permission | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> m.ApiResponse[m.MembershipsData]: ...
    async def group_memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        permission: m.Permission | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> m.ApiResponse[m.CollectionGroupMembershipsData]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...
    async def export(
        self,
        *,
        id: str,
        format: str | None = None,
    ) -> m.ApiResponse[m.FileOperationData]: ...
    async def export_all(
        self,
        *,
        format: str | None = None,
        include_attachments: bool | None = None,
        include_private: bool | None = None,
    ) -> m.ApiResponse[m.FileOperationData]: ...

class AsyncCommentsAPI(AsyncBaseAPI):
    async def create(
        self,
        *,
        document_id: str,
        id: str | None = None,
        parent_comment_id: str | None = None,
        data: dict[str, object] | None = None,
        text: str | None = None,
    ) -> m.ApiResponse[m.Comment]: ...
    async def info(
        self,
        *,
        id: str,
        include_anchor_text: bool | None = None,
    ) -> m.ApiResponse[m.Comment]: ...
    async def update(
        self,
        *,
        id: str,
        data: dict[str, object],
    ) -> m.ApiResponse[m.Comment]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...
    async def list(
        self,
        *,
        document_id: str | None = None,
        collection_id: str | None = None,
        include_anchor_text: bool | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Comment]]: ...

class AsyncDataAttributesAPI(AsyncBaseAPI):
    async def info(self, *, id: str) -> m.ApiResponse[m.DataAttribute]: ...
    async def list(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.DataAttribute]]: ...
    async def create(
        self,
        *,
        name: str,
        data_type: m.DataAttributeDataType,
        description: str | None = None,
        options: m.DataAttributeOptions | None = None,
        pinned: bool | None = None,
    ) -> m.ApiResponse[m.DataAttribute]: ...
    async def update(
        self,
        *,
        id: str,
        name: str,
        description: str | None = None,
        options: m.DataAttributeOptions | None = None,
        pinned: bool | None = None,
    ) -> m.ApiResponse[m.DataAttribute]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...

class AsyncDocumentsAPI(AsyncBaseAPI):
    async def info(
        self,
        *,
        id: str | None = None,
        share_id: str | None = None,
    ) -> m.ApiResponse[m.Document]: ...
    async def export(
        self,
        *,
        id: str,
        paper_size: str | None = None,
        signed_urls: int | None = None,
        include_child_documents: bool | None = None,
    ) -> m.ApiResponse[str]: ...
    async def list(
        self,
        *,
        collection_id: str | None = None,
        user_id: str | None = None,
        backlink_document_id: str | None = None,
        parent_document_id: str | None = None,
        status_filter: list[str] | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Document]]: ...
    async def documents(self, *, id: str) -> m.ApiResponse[m.NavigationNode]: ...
    async def drafts(
        self,
        *,
        collection_id: str | None = None,
        date_filter: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Document]]: ...
    async def viewed(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Document]]: ...
    async def answer_question(
        self,
        *,
        query: str,
        user_id: str | None = None,
        collection_id: str | None = None,
        document_id: str | None = None,
        status_filter: str | None = None,
        date_filter: str | None = None,
    ) -> m.AnswerQuestionResponse: ...
    async def search_titles(
        self,
        *,
        query: str,
        collection_id: str | None = None,
        user_id: str | None = None,
        document_id: str | None = None,
        status_filter: list[str] | None = None,
        date_filter: str | None = None,
        share_id: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Document]]: ...
    async def search(
        self,
        *,
        query: str,
        user_id: str | None = None,
        collection_id: str | None = None,
        document_id: str | None = None,
        status_filter: list[str] | None = None,
        date_filter: str | None = None,
        share_id: str | None = None,
        snippet_min_words: int | None = None,
        snippet_max_words: int | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.SearchMatch]]: ...
    async def create(
        self,
        *,
        title: str | None = None,
        text: str | None = None,
        id: str | None = None,
        icon: str | None = None,
        color: str | None = None,
        collection_id: str | None = None,
        parent_document_id: str | None = None,
        template_id: str | None = None,
        publish: bool | None = None,
        full_width: bool | None = None,
        created_at: str | None = None,
        data_attributes: list[m.DataAttributeValue] | None = None,
    ) -> m.ApiResponse[m.Document]: ...
    async def update(
        self,
        *,
        id: str,
        title: str | None = None,
        text: str | None = None,
        icon: str | None = None,
        color: str | None = None,
        full_width: bool | None = None,
        template_id: str | None = None,
        collection_id: str | None = None,
        insights_enabled: bool | None = None,
        edit_mode: m.TextEditMode | None = None,
        publish: bool | None = None,
        data_attributes: list[m.DataAttributeValue] | None = None,
    ) -> m.ApiResponse[m.Document]: ...
    async def templatize(
        self,
        *,
        id: str,
        publish: bool,
        collection_id: str | None = None,
    ) -> m.ApiResponse[m.Template]: ...
    async def unpublish(
        self,
        *,
        id: str,
        detach: bool | None = None,
    ) -> m.ApiResponse[m.Document]: ...
    async def move(
        self,
        *,
        id: str,
        collection_id: str | None = None,
        parent_document_id: str | None = None,
        index: int | None = None,
    ) -> m.ApiResponse[m.MoveData]: ...
    async def archive(self, *, id: str) -> m.ApiResponse[m.Document]: ...
    async def restore(
        self,
        *,
        id: str,
        collection_id: str | None = None,
        revision_id: str | None = None,
    ) -> m.ApiResponse[m.Document]: ...
    async def delete(self, *, id: str, permanent: bool | None = None) -> m.ApiResponse[None]: ...
    async def users(
        self,
        *,
        id: str,
        query: str | None = None,
        user_id: str | None = None,
    ) -> m.ApiResponse[list[m.User]]: ...
    async def memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        permission: m.Permission | None = None,
    ) -> m.ApiResponse[m.MembershipsData]: ...
    async def add_user(
        self,
        *,
        id: str,
        user_id: str,
        permission: m.Permission | None = None,
    ) -> m.ApiResponse[m.MembershipsData]: ...
    async def remove_user(self, *, id: str, user_id: str) -> m.ApiResponse[None]: ...
    async def archived(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Document]]: ...
    async def deleted(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Document]]: ...
    async def duplicate(
        self,
        *,
        id: str,
        title: str | None = None,
        recursive: bool | None = None,
        publish: bool | None = None,
        collection_id: str | None = None,
        parent_document_id: str | None = None,
    ) -> m.ApiResponse[m.DocumentsData]: ...
    async def add_group(
        self,
        *,
        id: str,
        group_id: str,
        permission: m.Permission | None = None,
    ) -> m.ApiResponse[m.DocumentGroupMembershipsData]: ...
    async def remove_group(self, *, id: str, group_id: str) -> m.ApiResponse[None]: ...
    async def group_memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        permission: m.Permission | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> m.ApiResponse[m.DocumentGroupMembershipsData]: ...
    async def empty_trash(self) -> m.ApiResponse[None]: ...

class AsyncEventsAPI(AsyncBaseAPI):
    async def list(
        self,
        *,
        name: str | None = None,
        actor_id: str | None = None,
        document_id: str | None = None,
        collection_id: str | None = None,
        audit_log: bool | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Event]]: ...

class AsyncFileOperationsAPI(AsyncBaseAPI):
    async def info(self, *, id: str) -> m.ApiResponse[m.FileOperation]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...
    async def redirect(self, *, id: str) -> m.ApiResponse[None]: ...
    async def list(
        self,
        *,
        type: str,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.FileOperation]]: ...

class AsyncGroupsAPI(AsyncBaseAPI):
    async def info(self, *, id: str) -> m.ApiResponse[m.Group]: ...
    async def list(
        self,
        *,
        user_id: str | None = None,
        external_id: str | None = None,
        query: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[m.GroupListData]: ...
    async def create(self, *, name: str) -> m.ApiResponse[m.Group]: ...
    async def update(self, *, id: str, name: str) -> m.ApiResponse[m.Group]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...
    async def memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> m.ApiResponse[m.GroupMembershipsData]: ...
    async def add_user(self, *, id: str, user_id: str) -> m.ApiResponse[m.GroupUsersData]: ...
    async def remove_user(
        self,
        *,
        id: str,
        user_id: str,
    ) -> m.ApiResponse[m.GroupRemoveUserData]: ...

class AsyncOAuthAuthenticationsAPI(AsyncBaseAPI):
    async def list(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> m.ApiResponse[list[m.OAuthAuthentication]]: ...
    async def delete(
        self,
        *,
        oauth_client_id: str,
        scope: list[str] | None = None,
    ) -> m.ApiResponse[None]: ...

class AsyncOAuthClientsAPI(AsyncBaseAPI):
    async def info(
        self,
        *,
        id: str | None = None,
        client_id: str | None = None,
    ) -> m.ApiResponse[m.OAuthClient]: ...
    async def list(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> m.ApiResponse[list[m.OAuthClient]]: ...
    async def create(
        self,
        *,
        name: str,
        redirect_uris: list[str],
        description: str | None = None,
        developer_name: str | None = None,
        developer_url: str | None = None,
        avatar_url: str | None = None,
        published: bool | None = None,
    ) -> m.ApiResponse[m.OAuthClient]: ...
    async def update(
        self,
        *,
        id: str,
        name: str | None = None,
        description: str | None = None,
        developer_name: str | None = None,
        developer_url: str | None = None,
        avatar_url: str | None = None,
        redirect_uris: list[str] | None = None,
        published: bool | None = None,
    ) -> m.ApiResponse[m.OAuthClient]: ...
    async def rotate_secret(self, *, id: str) -> m.ApiResponse[m.OAuthClient]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...

class AsyncRevisionsAPI(AsyncBaseAPI):
    async def info(self, *, id: str) -> m.ApiResponse[m.Revision]: ...
    async def list(
        self,
        *,
        document_id: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Revision]]: ...

class AsyncSharesAPI(AsyncBaseAPI):
    async def info(
        self,
        *,
        id: str | None = None,
        document_id: str | None = None,
    ) -> m.ApiResponse[m.Share]: ...
    async def list(
        self,
        *,
        query: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Share]]: ...
    async def create(self, *, document_id: str) -> m.ApiResponse[m.Share]: ...
    async def update(self, *, id: str, published: bool) -> m.ApiResponse[m.Share]: ...
    async def revoke(self, *, id: str) -> m.ApiResponse[None]: ...

class AsyncStarsAPI(AsyncBaseAPI):
    async def create(
        self,
        *,
        document_id: str | None = None,
        collection_id: str | None = None,
        index: str | None = None,
    ) -> m.ApiResponse[m.Star]: ...
    async def list(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> m.ApiResponse[m.StarListData]: ...
    async def update(self, *, id: str, index: str) -> m.ApiResponse[m.Star]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...

class AsyncTemplatesAPI(AsyncBaseAPI):
    async def create(
        self,
        *,
        title: str,
        data: dict[str, object],
        id: str | None = None,
        icon: str | None = None,
        color: str | None = None,
        collection_id: str | None = None,
    ) -> m.ApiResponse[m.Template]: ...
    async def list(
        self,
        *,
        collection_id: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.Template]]: ...
    async def info(self, *, id: str) -> m.ApiResponse[m.Template]: ...
    async def update(
        self,
        *,
        id: str,
        title: str | None = None,
        data: dict[str, object] | None = None,
        icon: str | None = None,
        color: str | None = None,
        full_width: bool | None = None,
        collection_id: str | None = None,
    ) -> m.ApiResponse[m.Template]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...
    async def restore(self, *, id: str) -> m.ApiResponse[m.Template]: ...
    async def duplicate(
        self,
        *,
        id: str,
        title: str | None = None,
        collection_id: str | None = None,
    ) -> m.ApiResponse[m.Template]: ...

class AsyncUsersAPI(AsyncBaseAPI):
    async def invite(self, *, invites: list[m.Invite]) -> m.ApiResponse[m.InviteData]: ...
    async def info(self, *, id: str) -> m.ApiResponse[m.User]: ...
    async def list(
        self,
        *,
        query: str | None = None,
        emails: list[str] | None = None,
        filter: str | None = None,
        role: m.UserRole | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> m.ApiResponse[list[m.User]]: ...
    async def update(
        self,
        *,
        name: str | None = None,
        language: str | None = None,
        avatar_url: str | None = None,
    ) -> m.ApiResponse[m.User]: ...
    async def update_role(self, *, id: str, role: m.UserRole) -> m.ApiResponse[m.User]: ...
    async def suspend(self, *, id: str) -> m.ApiResponse[m.User]: ...
    async def activate(self, *, id: str) -> m.ApiResponse[m.User]: ...
    async def delete(self, *, id: str) -> m.ApiResponse[None]: ...

class AsyncViewsAPI(AsyncBaseAPI):
    async def list(
        self,
        *,
        document_id: str,
        include_suspended: bool | None = None,
    ) -> m.ApiResponse[list[m.View]]: ...
    async def create(self, *, document_id: str) -> m.ApiResponse[m.View]: ...

class AsyncOutlineClient:
    auth: AsyncAuthAPI
    attachments: AsyncAttachmentsAPI
    comments: AsyncCommentsAPI
    collections: AsyncCollectionsAPI
    data_attributes: AsyncDataAttributesAPI
    documents: AsyncDocumentsAPI
    events: AsyncEventsAPI
    file_operations: AsyncFileOperationsAPI
    groups: AsyncGroupsAPI
    oauth_authentications: AsyncOAuthAuthenticationsAPI
    oauth_clients: AsyncOAuthClientsAPI
    revisions: AsyncRevisionsAPI
    shares: AsyncSharesAPI
    stars: AsyncStarsAPI
    templates: AsyncTemplatesAPI
    users: AsyncUsersAPI
    views: AsyncViewsAPI

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        transport: httpx.AsyncBaseTransport | None = None,
        client: httpx.AsyncClient | None = None,
    ) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> Self: ...
    async def __aexit__(self, exc_type: object, exc: object, tb: object) -> None: ...
    async def _post(
        self,
        method_name: str,
        response_model: type[ModelT],
        *,
        payload: Mapping[str, object] | None = None,
    ) -> ModelT: ...
    def _parse_response(self, response: httpx.Response, response_model: type[ModelT]) -> ModelT: ...
