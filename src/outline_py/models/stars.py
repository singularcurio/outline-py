from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.documents import Document


class Star(OutlineModel):
    id: str | None = None
    index: str | None = None
    document_id: str | None = None
    collection_id: str | None = None
    document_url: str | None = None
    created_at: datetime | None = None


class StarListData(OutlineModel):
    stars: list[Star] | None = None
    documents: list[Document] | None = None
