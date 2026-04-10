from __future__ import annotations

from datetime import datetime
from enum import Enum

from outline_py.models.base import OutlineModel


class DataAttributeDataType(str, Enum):
    STRING = "string"
    NUMBER = "number"
    BOOLEAN = "boolean"
    LIST = "list"


class DataAttributeOption(OutlineModel):
    value: str | None = None
    color: str | None = None


class DataAttributeOptions(OutlineModel):
    icon: str | None = None
    options: list[DataAttributeOption] | None = None


class DataAttribute(OutlineModel):
    id: str | None = None
    name: str | None = None
    description: str | None = None
    data_type: DataAttributeDataType | None = None
    options: DataAttributeOptions | None = None
    pinned: bool | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    deleted_at: datetime | None = None
