from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.collections import Collection
from outline_py.models.users import User


class FileOperation(OutlineModel):
    id: str | None = None
    type: str | None = None
    state: str | None = None
    collection: Collection | None = None
    user: User | None = None
    size: int | None = None
    created_at: datetime | None = None


class FileOperationData(OutlineModel):
    file_operation: FileOperation | None = None
