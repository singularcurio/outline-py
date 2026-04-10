from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import ApiResponse, OAuthAuthentication, OAuthClient


class OAuthClientsAPI(BaseAPI):
    def info(
        self, *, id: str | None = None, client_id: str | None = None
    ) -> ApiResponse[OAuthClient]:
        payload = drop_none({"id": id, "clientId": client_id})
        return self._post("oauthClients.info", ApiResponse[OAuthClient], payload=payload)

    def list(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> ApiResponse[list[OAuthClient]]:
        payload = drop_none({"offset": offset, "limit": limit})
        return self._post("oauthClients.list", ApiResponse[list[OAuthClient]], payload=payload)

    def create(
        self,
        *,
        name: str,
        redirect_uris: list[str],
        description: str | None = None,
        developer_name: str | None = None,
        developer_url: str | None = None,
        avatar_url: str | None = None,
        published: bool | None = None,
    ) -> ApiResponse[OAuthClient]:
        payload = drop_none(
            {
                "name": name,
                "redirectUris": redirect_uris,
                "description": description,
                "developerName": developer_name,
                "developerUrl": developer_url,
                "avatarUrl": avatar_url,
                "published": published,
            }
        )
        return self._post("oauthClients.create", ApiResponse[OAuthClient], payload=payload)

    def update(
        self,
        *,
        id: str,
        name: str | None = None,
        description: str | None = None,
        developer_name: str | None = None,
        developer_url: str | None = None,
        avatar_url: str | None = None,
        redirect_uris: list[str] | None = None,
        published: bool | None = None,
    ) -> ApiResponse[OAuthClient]:
        payload = drop_none(
            {
                "id": id,
                "name": name,
                "description": description,
                "developerName": developer_name,
                "developerUrl": developer_url,
                "avatarUrl": avatar_url,
                "redirectUris": redirect_uris,
                "published": published,
            }
        )
        return self._post("oauthClients.update", ApiResponse[OAuthClient], payload=payload)

    def rotate_secret(self, *, id: str) -> ApiResponse[OAuthClient]:
        return self._post(
            "oauthClients.rotate_secret",
            ApiResponse[OAuthClient],
            payload={"id": id},
        )

    def delete(self, *, id: str) -> ApiResponse[None]:
        return self._post("oauthClients.delete", ApiResponse[None], payload={"id": id})


class OAuthAuthenticationsAPI(BaseAPI):
    def list(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> ApiResponse[list[OAuthAuthentication]]:
        payload = drop_none({"offset": offset, "limit": limit})
        return self._post(
            "oauthAuthentications.list",
            ApiResponse[list[OAuthAuthentication]],
            payload=payload,
        )

    def delete(self, *, oauth_client_id: str, scope: list[str] | None = None) -> ApiResponse[None]:
        payload = drop_none({"oauthClientId": oauth_client_id, "scope": scope})
        return self._post("oauthAuthentications.delete", ApiResponse[None], payload=payload)
