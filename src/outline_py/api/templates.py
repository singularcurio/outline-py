from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, Template


class TemplatesAPI(BaseAPI):
    def create(
        self,
        *,
        title: str,
        data: dict[str, object],
        id: str | None = None,
        icon: str | None = None,
        color: str | None = None,
        collection_id: str | None = None,
    ) -> ApiResponse[Template]:
        payload = drop_none(
            {
                "id": id,
                "title": title,
                "data": data,
                "icon": icon,
                "color": color,
                "collectionId": collection_id,
            }
        )
        return self._post("templates.create", ApiResponse[Template], payload=payload)

    def list(
        self,
        *,
        collection_id: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Template]]:
        payload = drop_none(
            {
                "collectionId": collection_id,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("templates.list", ApiResponse[list[Template]], payload=payload)

    def info(self, *, id: str) -> ApiResponse[Template]:
        return self._post("templates.info", ApiResponse[Template], payload={"id": id})

    def update(
        self,
        *,
        id: str,
        title: str | None = None,
        data: dict[str, object] | None = None,
        icon: str | None = None,
        color: str | None = None,
        full_width: bool | None = None,
        collection_id: str | None = None,
    ) -> ApiResponse[Template]:
        payload = drop_none(
            {
                "id": id,
                "title": title,
                "data": data,
                "icon": icon,
                "color": color,
                "fullWidth": full_width,
                "collectionId": collection_id,
            }
        )
        return self._post("templates.update", ApiResponse[Template], payload=payload)

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("templates.delete", ApiResponse[None], payload={"id": id})

    def restore(self, *, id: str) -> ApiResponse[Template]:
        return self._post("templates.restore", ApiResponse[Template], payload={"id": id})

    def duplicate(
        self,
        *,
        id: str,
        title: str | None = None,
        collection_id: str | None = None,
    ) -> ApiResponse[Template]:
        payload = drop_none({"id": id, "title": title, "collectionId": collection_id})
        return self._post("templates.duplicate", ApiResponse[Template], payload=payload)
