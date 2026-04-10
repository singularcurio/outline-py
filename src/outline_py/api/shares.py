from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, Share


class SharesAPI(BaseAPI):
    def info(self, *, id: str | None = None, document_id: str | None = None) -> ApiResponse[Share]:
        payload = drop_none({"id": id, "documentId": document_id})
        return self._post("shares.info", ApiResponse[Share], payload=payload)

    def list(
        self,
        *,
        query: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Share]]:
        payload = drop_none(
            {
                "query": query,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("shares.list", ApiResponse[list[Share]], payload=payload)

    def create(self, *, document_id: str) -> ApiResponse[Share]:
        return self._post("shares.create", ApiResponse[Share], payload={"documentId": document_id})

    def update(self, *, id: str, published: bool) -> ApiResponse[Share]:
        return self._post(
            "shares.update",
            ApiResponse[Share],
            payload={"id": id, "published": published},
        )

    def revoke(self, *, id: str) -> ApiResponse[None]:
        return self._post("shares.revoke", ApiResponse[None], payload={"id": id})
