from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, Invite, InviteData, User, UserRole


class UsersAPI(BaseAPI):
    def invite(self, *, invites: list[Invite]) -> ApiResponse[InviteData]:
        payload = {
            "invites": [invite.model_dump(by_alias=True, exclude_none=True) for invite in invites]
        }
        return self._post("users.invite", ApiResponse[InviteData], payload=payload)

    def info(self, *, id: str) -> ApiResponse[User]:
        return self._post("users.info", ApiResponse[User], payload={"id": id})

    def list(
        self,
        *,
        query: str | None = None,
        emails: list[str] | None = None,
        filter: str | None = None,
        role: UserRole | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[User]]:
        payload = drop_none(
            {
                "query": query,
                "emails": emails,
                "filter": filter,
                "role": role.value if role else None,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("users.list", ApiResponse[list[User]], payload=payload)

    def update(
        self,
        *,
        name: str | None = None,
        language: str | None = None,
        avatar_url: str | None = None,
    ) -> ApiResponse[User]:
        payload = drop_none({"name": name, "language": language, "avatarUrl": avatar_url})
        return self._post("users.update", ApiResponse[User], payload=payload)

    def update_role(self, *, id: str, role: UserRole) -> ApiResponse[User]:
        return self._post(
            "users.update_role",
            ApiResponse[User],
            payload={"id": id, "role": role.value},
        )

    def suspend(self, *, id: str) -> ApiResponse[User]:
        return self._post("users.suspend", ApiResponse[User], payload={"id": id})

    def activate(self, *, id: str) -> ApiResponse[User]:
        return self._post("users.activate", ApiResponse[User], payload={"id": id})

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("users.delete", ApiResponse[None], payload={"id": id})
