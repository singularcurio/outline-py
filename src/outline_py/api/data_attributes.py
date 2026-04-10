from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import (
    ApiResponse,
    DataAttribute,
    DataAttributeDataType,
    DataAttributeOptions,
)


class DataAttributesAPI(BaseAPI):
    def info(self, *, id: str) -> ApiResponse[DataAttribute]:
        return self._post("dataAttributes.info", ApiResponse[DataAttribute], payload={"id": id})

    def list(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[DataAttribute]]:
        payload = drop_none(
            {"offset": offset, "limit": limit, "sort": sort, "direction": direction}
        )
        return self._post("dataAttributes.list", ApiResponse[list[DataAttribute]], payload=payload)

    def create(
        self,
        *,
        name: str,
        data_type: DataAttributeDataType,
        description: str | None = None,
        options: DataAttributeOptions | None = None,
        pinned: bool | None = None,
    ) -> ApiResponse[DataAttribute]:
        payload = drop_none(
            {
                "name": name,
                "dataType": data_type.value,
                "description": description,
                "options": options.model_dump(by_alias=True, exclude_none=True)
                if options
                else None,
                "pinned": pinned,
            }
        )
        return self._post("dataAttributes.create", ApiResponse[DataAttribute], payload=payload)

    def update(
        self,
        *,
        id: str,
        name: str,
        description: str | None = None,
        options: DataAttributeOptions | None = None,
        pinned: bool | None = None,
    ) -> ApiResponse[DataAttribute]:
        payload = drop_none(
            {
                "id": id,
                "name": name,
                "description": description,
                "options": options.model_dump(by_alias=True, exclude_none=True)
                if options
                else None,
                "pinned": pinned,
            }
        )
        return self._post("dataAttributes.update", ApiResponse[DataAttribute], payload=payload)

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("dataAttributes.delete", ApiResponse[None], payload={"id": id})
