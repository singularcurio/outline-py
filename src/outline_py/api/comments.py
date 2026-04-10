from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, Comment


class CommentsAPI(BaseAPI):
    def create(
        self,
        *,
        document_id: str,
        id: str | None = None,
        parent_comment_id: str | None = None,
        data: dict[str, object] | None = None,
        text: str | None = None,
    ) -> ApiResponse[Comment]:
        payload = drop_none(
            {
                "id": id,
                "documentId": document_id,
                "parentCommentId": parent_comment_id,
                "data": data,
                "text": text,
            }
        )
        return self._post("comments.create", ApiResponse[Comment], payload=payload)

    def info(self, *, id: str, include_anchor_text: bool | None = None) -> ApiResponse[Comment]:
        payload = drop_none({"id": id, "includeAnchorText": include_anchor_text})
        return self._post("comments.info", ApiResponse[Comment], payload=payload)

    def update(self, *, id: str, data: dict[str, object]) -> ApiResponse[Comment]:
        return self._post("comments.update", ApiResponse[Comment], payload={"id": id, "data": data})

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("comments.delete", ApiResponse[None], payload={"id": id})

    def list(
        self,
        *,
        document_id: str | None = None,
        collection_id: str | None = None,
        include_anchor_text: bool | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Comment]]:
        payload = drop_none(
            {
                "documentId": document_id,
                "collectionId": collection_id,
                "includeAnchorText": include_anchor_text,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("comments.list", ApiResponse[list[Comment]], payload=payload)
