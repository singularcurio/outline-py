from __future__ import annotations

from outline_py.models.base import OutlineModel
from outline_py.models.collections import Group
from outline_py.models.users import User


class GroupMembership(OutlineModel):
    id: str | None = None
    group_id: str | None = None
    user_id: str | None = None
    user: User | None = None


class GroupListData(OutlineModel):
    groups: list[Group] | None = None
    group_memberships: list[GroupMembership] | None = None


class GroupMembershipsData(OutlineModel):
    users: list[User] | None = None
    group_memberships: list[GroupMembership] | None = None


class GroupUsersData(OutlineModel):
    users: list[User] | None = None
    groups: list[Group] | None = None
    group_memberships: list[GroupMembership] | None = None


class GroupRemoveUserData(OutlineModel):
    groups: list[Group] | None = None
