from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.users import User


class View(OutlineModel):
    id: str | None = None
    document_id: str | None = None
    first_viewed_at: datetime | None = None
    last_viewed_at: datetime | None = None
    count: int | None = None
    user: User | None = None
