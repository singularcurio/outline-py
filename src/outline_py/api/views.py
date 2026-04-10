from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, View


class ViewsAPI(BaseAPI):
    def list(
        self, *, document_id: str, include_suspended: bool | None = None
    ) -> ApiResponse[list[View]]:
        payload = drop_none({"documentId": document_id, "includeSuspended": include_suspended})
        return self._post("views.list", ApiResponse[list[View]], payload=payload)

    def create(self, *, document_id: str) -> ApiResponse[View]:
        return self._post("views.create", ApiResponse[View], payload={"documentId": document_id})
