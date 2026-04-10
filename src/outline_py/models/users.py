from __future__ import annotations

from datetime import datetime
from enum import Enum

from outline_py.models.base import OutlineModel


class UserRole(str, Enum):
    ADMIN = "admin"
    MEMBER = "member"
    VIEWER = "viewer"
    GUEST = "guest"


class User(OutlineModel):
    id: str | None = None
    name: str | None = None
    avatar_url: str | None = None
    email: str | None = None
    role: UserRole | None = None
    is_suspended: bool | None = None
    last_active_at: datetime | None = None
    created_at: datetime | None = None


class Team(OutlineModel):
    id: str | None = None
    name: str | None = None
    avatar_url: str | None = None
    sharing: bool | None = None
    default_collection_id: str | None = None
    default_user_role: UserRole | None = None
    member_collection_create: bool | None = None
    document_embeds: bool | None = None
    collaborative_editing: bool | None = None
    invite_required: bool | None = None
    allowed_domains: list[str] | None = None
    guest_signin: bool | None = None
    subdomain: str | None = None
    url: str | None = None


class Invite(OutlineModel):
    name: str | None = None
    email: str | None = None
    role: UserRole | None = None


class InviteData(OutlineModel):
    sent: list[Invite] | None = None
    users: list[User] | None = None
