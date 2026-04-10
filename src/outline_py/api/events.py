from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, Event


class EventsAPI(BaseAPI):
    def list(
        self,
        *,
        name: str | None = None,
        actor_id: str | None = None,
        document_id: str | None = None,
        collection_id: str | None = None,
        audit_log: bool | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Event]]:
        payload = drop_none(
            {
                "name": name,
                "actorId": actor_id,
                "documentId": document_id,
                "collectionId": collection_id,
                "auditLog": audit_log,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("events.list", ApiResponse[list[Event]], payload=payload)
