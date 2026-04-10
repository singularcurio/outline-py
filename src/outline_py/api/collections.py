from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import (
    ApiResponse,
    Collection,
    CollectionGroupMembershipsData,
    CollectionStatus,
    FileOperationData,
    MembershipsData,
    NavigationNode,
    Permission,
)


class CollectionsAPI(BaseAPI):
    def info(self, *, id: str) -> ApiResponse[Collection]:
        return self._post("collections.info", ApiResponse[Collection], payload={"id": id})

    def documents(self, *, id: str) -> ApiResponse[list[NavigationNode]]:
        return self._post(
            "collections.documents",
            ApiResponse[list[NavigationNode]],
            payload={"id": id},
        )

    def list(
        self,
        *,
        query: str | None = None,
        status_filter: list[CollectionStatus] | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Collection]]:
        payload = drop_none(
            {
                "query": query,
                "statusFilter": [item.value for item in status_filter] if status_filter else None,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("collections.list", ApiResponse[list[Collection]], payload=payload)

    def create(
        self,
        *,
        name: str,
        description: str | None = None,
        permission: Permission | None = None,
        icon: str | None = None,
        color: str | None = None,
        sharing: bool | None = None,
    ) -> ApiResponse[Collection]:
        payload = drop_none(
            {
                "name": name,
                "description": description,
                "permission": permission.value if permission else None,
                "icon": icon,
                "color": color,
                "sharing": sharing,
            }
        )
        return self._post("collections.create", ApiResponse[Collection], payload=payload)

    def update(
        self,
        *,
        id: str,
        name: str | None = None,
        description: str | None = None,
        permission: Permission | None = None,
        icon: str | None = None,
        color: str | None = None,
        sharing: bool | None = None,
    ) -> ApiResponse[Collection]:
        payload = drop_none(
            {
                "id": id,
                "name": name,
                "description": description,
                "permission": permission.value if permission else None,
                "icon": icon,
                "color": color,
                "sharing": sharing,
            }
        )
        return self._post("collections.update", ApiResponse[Collection], payload=payload)

    def memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        permission: Permission | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> ApiResponse[MembershipsData]:
        payload = drop_none(
            {
                "id": id,
                "query": query,
                "permission": permission.value if permission else None,
                "offset": offset,
                "limit": limit,
            }
        )
        return self._post("collections.memberships", ApiResponse[MembershipsData], payload=payload)

    def group_memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        permission: Permission | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> ApiResponse[CollectionGroupMembershipsData]:
        payload = drop_none(
            {
                "id": id,
                "query": query,
                "permission": permission.value if permission else None,
                "offset": offset,
                "limit": limit,
            }
        )
        return self._post(
            "collections.group_memberships",
            ApiResponse[CollectionGroupMembershipsData],
            payload=payload,
        )

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("collections.delete", ApiResponse[None], payload={"id": id})

    def export(self, *, id: str, format: str | None = None) -> ApiResponse[FileOperationData]:
        payload = drop_none({"id": id, "format": format})
        return self._post("collections.export", ApiResponse[FileOperationData], payload=payload)

    def export_all(
        self,
        *,
        format: str | None = None,
        include_attachments: bool | None = None,
        include_private: bool | None = None,
    ) -> ApiResponse[FileOperationData]:
        payload = drop_none(
            {
                "format": format,
                "includeAttachments": include_attachments,
                "includePrivate": include_private,
            }
        )
        return self._post("collections.export_all", ApiResponse[FileOperationData], payload=payload)
