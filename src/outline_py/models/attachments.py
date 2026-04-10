from __future__ import annotations

from outline_py.models.base import OutlineModel


class Attachment(OutlineModel):
    content_type: str | None = None
    size: int | None = None
    name: str | None = None
    url: str | None = None
    document_id: str | None = None


class AttachmentCreateData(OutlineModel):
    max_upload_size: int | None = None
    upload_url: str | None = None
    form: dict[str, object] | None = None
    attachment: Attachment | None = None
