from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.users import User


class Event(OutlineModel):
    id: str | None = None
    name: str | None = None
    model_id: str | None = None
    actor_id: str | None = None
    actor_ip_address: str | None = None
    collection_id: str | None = None
    document_id: str | None = None
    created_at: datetime | None = None
    data: dict[str, object] | None = None
    actor: User | None = None
