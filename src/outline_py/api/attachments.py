from __future__ import annotations

from outline_py.core.http import BaseAPI
from outline_py.models import ApiResponse, AttachmentCreateData


class AttachmentsAPI(BaseAPI):
    def create(
        self,
        *,
        name: str,
        content_type: str,
        size: int,
        document_id: str | None = None,
    ) -> ApiResponse[AttachmentCreateData]:
        payload = {
            "name": name,
            "contentType": content_type,
            "size": size,
        }
        if document_id is not None:
            payload["documentId"] = document_id
        return self._post("attachments.create", ApiResponse[AttachmentCreateData], payload=payload)

    def redirect(self, *, id: str) -> ApiResponse[None]:
        return self._post("attachments.redirect", ApiResponse[None], payload={"id": id})

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("attachments.delete", ApiResponse[None], payload={"id": id})
