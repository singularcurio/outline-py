from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.users import User


class Template(OutlineModel):
    id: str | None = None
    url: str | None = None
    url_id: str | None = None
    title: str | None = None
    data: dict[str, object] | None = None
    icon: str | None = None
    color: str | None = None
    full_width: bool | None = None
    collection_id: str | None = None
    created_at: datetime | None = None
    created_by: User | None = None
    updated_at: datetime | None = None
    updated_by: User | None = None
    deleted_at: datetime | None = None
    published_at: datetime | None = None
