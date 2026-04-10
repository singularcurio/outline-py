from __future__ import annotations

from enum import Enum
from typing import Generic, TypeVar

from outline_py.models.base import OutlineModel


class Permission(str, Enum):
    READ = "read"
    READ_WRITE = "read_write"


class TextEditMode(str, Enum):
    APPEND = "append"
    PREPEND = "prepend"
    REPLACE = "replace"


class CollectionStatus(str, Enum):
    ARCHIVED = "archived"


class Pagination(OutlineModel):
    offset: int | None = None
    limit: int | None = None


class SortInfo(OutlineModel):
    field: str | None = None
    direction: str | None = None


class Policy(OutlineModel):
    id: str | None = None
    abilities: dict[str, bool | list[str]] | None = None


DataT = TypeVar("DataT")


class ApiResponse(OutlineModel, Generic[DataT]):
    data: DataT | None = None
    policies: list[Policy] | None = None
    pagination: Pagination | None = None
    success: bool | None = None
