from __future__ import annotations

from outline_py.models.base import OutlineModel
from outline_py.models.users import Team, User


class AuthService(OutlineModel):
    id: str | None = None
    name: str | None = None
    auth_url: str | None = None


class AuthConfig(OutlineModel):
    name: str | None = None
    hostname: str | None = None
    services: list[AuthService] | None = None


class Auth(OutlineModel):
    user: User | None = None
    team: Team | None = None
