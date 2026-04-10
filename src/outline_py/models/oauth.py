from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel


class OAuthClient(OutlineModel):
    id: str | None = None
    name: str | None = None
    description: str | None = None
    developer_name: str | None = None
    developer_url: str | None = None
    avatar_url: str | None = None
    client_id: str | None = None
    client_secret: str | None = None
    redirect_uris: list[str] | None = None
    published: bool | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None


class OAuthAuthentication(OutlineModel):
    id: str | None = None
    oauth_client_id: str | None = None
    user_id: str | None = None
    scope: list[str] | None = None
    last_active_at: datetime | None = None
