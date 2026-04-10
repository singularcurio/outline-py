from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, Revision


class RevisionsAPI(BaseAPI):
    def info(self, *, id: str) -> ApiResponse[Revision]:
        return self._post("revisions.info", ApiResponse[Revision], payload={"id": id})

    def list(
        self,
        *,
        document_id: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Revision]]:
        payload = drop_none(
            {
                "documentId": document_id,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("revisions.list", ApiResponse[list[Revision]], payload=payload)
