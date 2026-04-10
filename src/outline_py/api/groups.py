from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import (
    ApiResponse,
    Group,
    GroupListData,
    GroupMembershipsData,
    GroupRemoveUserData,
    GroupUsersData,
)


class GroupsAPI(BaseAPI):
    def info(self, *, id: str) -> ApiResponse[Group]:
        return self._post("groups.info", ApiResponse[Group], payload={"id": id})

    def list(
        self,
        *,
        user_id: str | None = None,
        external_id: str | None = None,
        query: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[GroupListData]:
        payload = drop_none(
            {
                "userId": user_id,
                "externalId": external_id,
                "query": query,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("groups.list", ApiResponse[GroupListData], payload=payload)

    def create(self, *, name: str) -> ApiResponse[Group]:
        return self._post("groups.create", ApiResponse[Group], payload={"name": name})

    def update(self, *, id: str, name: str) -> ApiResponse[Group]:
        return self._post("groups.update", ApiResponse[Group], payload={"id": id, "name": name})

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("groups.delete", ApiResponse[None], payload={"id": id})

    def memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> ApiResponse[GroupMembershipsData]:
        payload = drop_none({"id": id, "query": query, "offset": offset, "limit": limit})
        return self._post("groups.memberships", ApiResponse[GroupMembershipsData], payload=payload)

    def add_user(self, *, id: str, user_id: str) -> ApiResponse[GroupUsersData]:
        return self._post(
            "groups.add_user",
            ApiResponse[GroupUsersData],
            payload={"id": id, "userId": user_id},
        )

    def remove_user(self, *, id: str, user_id: str) -> ApiResponse[GroupRemoveUserData]:
        return self._post(
            "groups.remove_user",
            ApiResponse[GroupRemoveUserData],
            payload={"id": id, "userId": user_id},
        )
