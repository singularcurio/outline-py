from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.users import User


class Share(OutlineModel):
    id: str | None = None
    document_title: str | None = None
    document_url: str | None = None
    url: str | None = None
    published: bool | None = None
    include_child_documents: bool | None = None
    created_at: datetime | None = None
    created_by: User | None = None
    updated_at: datetime | None = None
    last_accessed_at: datetime | None = None
