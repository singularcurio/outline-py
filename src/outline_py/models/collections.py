from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.common import Permission, SortInfo
from outline_py.models.users import User


class NavigationNode(OutlineModel):
    id: str | None = None
    title: str | None = None
    url: str | None = None
    children: list[NavigationNode] | None = None


class Collection(OutlineModel):
    id: str | None = None
    url_id: str | None = None
    name: str | None = None
    description: str | None = None
    sort: SortInfo | None = None
    index: str | None = None
    color: str | None = None
    icon: str | None = None
    permission: Permission | None = None
    sharing: bool | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    deleted_at: datetime | None = None
    archived_at: datetime | None = None
    archived_by: User | None = None


class Membership(OutlineModel):
    id: str | None = None
    user_id: str | None = None
    collection_id: str | None = None
    permission: Permission | None = None


class Group(OutlineModel):
    id: str | None = None
    name: str | None = None
    member_count: int | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None


class CollectionGroupMembership(OutlineModel):
    id: str | None = None
    group_id: str | None = None
    collection_id: str | None = None
    permission: Permission | None = None


class MembershipsData(OutlineModel):
    users: list[User] | None = None
    memberships: list[Membership] | None = None


class CollectionGroupMembershipsData(OutlineModel):
    groups: list[Group] | None = None
    collection_group_memberships: list[CollectionGroupMembership] | None = None
