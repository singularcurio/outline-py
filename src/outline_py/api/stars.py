from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, Star, StarListData


class StarsAPI(BaseAPI):
    def create(
        self,
        *,
        document_id: str | None = None,
        collection_id: str | None = None,
        index: str | None = None,
    ) -> ApiResponse[Star]:
        payload = drop_none(
            {"documentId": document_id, "collectionId": collection_id, "index": index}
        )
        return self._post("stars.create", ApiResponse[Star], payload=payload)

    def list(
        self, *, offset: int | None = None, limit: int | None = None
    ) -> ApiResponse[StarListData]:
        payload = drop_none({"offset": offset, "limit": limit})
        return self._post("stars.list", ApiResponse[StarListData], payload=payload)

    def update(self, *, id: str, index: str) -> ApiResponse[Star]:
        return self._post("stars.update", ApiResponse[Star], payload={"id": id, "index": index})

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("stars.delete", ApiResponse[None], payload={"id": id})
