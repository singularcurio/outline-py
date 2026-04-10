from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, FileOperation


class FileOperationsAPI(BaseAPI):
    def info(self, *, id: str) -> ApiResponse[FileOperation]:
        return self._post("fileOperations.info", ApiResponse[FileOperation], payload={"id": id})

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("fileOperations.delete", ApiResponse[None], payload={"id": id})

    def redirect(self, *, id: str) -> ApiResponse[None]:
        return self._post("fileOperations.redirect", ApiResponse[None], payload={"id": id})

    def list(
        self,
        *,
        type: str,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[FileOperation]]:
        payload = drop_none(
            {
                "type": type,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("fileOperations.list", ApiResponse[list[FileOperation]], payload=payload)
