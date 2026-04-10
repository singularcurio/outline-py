from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.users import User


class Revision(OutlineModel):
    id: str | None = None
    document_id: str | None = None
    title: str | None = None
    text: str | None = None
    created_at: datetime | None = None
    created_by: User | None = None
