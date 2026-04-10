from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.users import User


class Comment(OutlineModel):
    id: str | None = None
    data: dict[str, object] | None = None
    document_id: str | None = None
    parent_comment_id: str | None = None
    created_at: datetime | None = None
    created_by: User | None = None
    updated_at: datetime | None = None
    updated_by: User | None = None
    anchor_text: str | None = None
