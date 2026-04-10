from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from typing import Annotated, Any

import typer
from rich.console import Console
from rich.markdown import Markdown

from outline_py.client import DEFAULT_BASE_URL, OutlineAPIError, OutlineClient
from outline_py.models import Permission

app = typer.Typer(help="CLI for the Outline API.")
common_app = typer.Typer(help="Typed commands for common workflows.")
console = Console()


@dataclass(slots=True)
class CLIConfig:
    api_key: str | None
    base_url: str
    timeout: float


def _get_config(ctx: typer.Context) -> CLIConfig:
    config = ctx.obj
    if not isinstance(config, CLIConfig):
        raise typer.Exit(code=1)
    return config


def _get_client(ctx: typer.Context) -> OutlineClient:
    config = _get_config(ctx)
    return OutlineClient(
        api_key=config.api_key,
        base_url=config.base_url,
        timeout=config.timeout,
    )


def _parse_payload(payload: str) -> dict[str, Any]:
    try:
        parsed = json.loads(payload)
    except json.JSONDecodeError as exc:
        raise typer.BadParameter(f"Invalid JSON payload: {exc.msg}") from exc

    if not isinstance(parsed, dict):
        raise typer.BadParameter("Payload must decode to a JSON object.")

    return parsed


def _emit(value: Any) -> None:
    if hasattr(value, "model_dump"):
        rendered = value.model_dump(mode="json", by_alias=True, exclude_none=True)
        typer.echo(json.dumps(rendered, indent=2))
        return

    typer.echo(json.dumps(value, indent=2))


def _render_markdown(text: str) -> None:
    console.print(Markdown(text))


def _compact_kwargs(**kwargs: object) -> dict[str, object]:
    return {key: value for key, value in kwargs.items() if value is not None}


def _invoke(method: Callable[..., Any], payload: dict[str, Any]) -> None:
    try:
        result = method(**payload)
    except TypeError as exc:
        raise typer.BadParameter(str(exc)) from exc
    except OutlineAPIError as exc:
        message = f"{exc.status_code}: {exc}"
        if exc.error:
            message = f"{message} [{exc.error}]"
        typer.echo(message, err=True)
        raise typer.Exit(code=1) from exc

    _emit(result)


@app.callback()
def main(
    ctx: typer.Context,
    api_key: str | None = typer.Option(
        default=None,
        envvar="OUTLINE_API_KEY",
        help="Outline API key. Falls back to OUTLINE_API_KEY.",
    ),
    base_url: str = typer.Option(
        default=DEFAULT_BASE_URL,
        envvar="OUTLINE_BASE_URL",
        help="Outline API base URL. Falls back to OUTLINE_BASE_URL.",
    ),
    timeout: float = typer.Option(
        default=30.0,
        envvar="OUTLINE_TIMEOUT",
        help="HTTP timeout in seconds. Falls back to OUTLINE_TIMEOUT.",
    ),
) -> None:
    ctx.obj = CLIConfig(api_key=api_key, base_url=base_url, timeout=timeout)


def _add_group(name: str, help_text: str, method_names: list[str]) -> None:
    group = typer.Typer(help=help_text)

    for method_name in method_names:
        command_name = method_name.replace("_", "-")

        def command(
            ctx: typer.Context,
            payload: str = typer.Option(
                "{}",
                "--payload",
                help="JSON payload using the method's snake_case parameter names.",
            ),
            *,
            _method_name: str = method_name,
        ) -> None:
            method_payload = _parse_payload(payload)
            with _get_client(ctx) as client:
                group_client = getattr(client, name)
                method = getattr(group_client, _method_name)
                _invoke(method, method_payload)

        group.command(command_name)(command)

    app.add_typer(group, name=name)


@common_app.command("whoami")
def whoami(ctx: typer.Context) -> None:
    with _get_client(ctx) as client:
        _emit(client.auth.info())


@common_app.command("search")
def search_documents(
    ctx: typer.Context,
    query: str = typer.Argument(..., help="Search query."),
    collection_id: str | None = typer.Option(None, help="Filter to a collection."),
    user_id: str | None = typer.Option(None, help="Filter to a user."),
    document_id: str | None = typer.Option(None, help="Filter to a document."),
    limit: int | None = typer.Option(None, help="Maximum number of results."),
    offset: int | None = typer.Option(None, help="Pagination offset."),
    sort: str | None = typer.Option(None, help="Sort field."),
    direction: str | None = typer.Option(None, help="Sort direction."),
) -> None:
    with _get_client(ctx) as client:
        payload = _compact_kwargs(
            query=query,
            collection_id=collection_id,
            user_id=user_id,
            document_id=document_id,
            limit=limit,
            offset=offset,
            sort=sort,
            direction=direction,
        )
        _emit(client.documents.search(**payload))


@common_app.command("doc-info")
def document_info(
    ctx: typer.Context,
    id: str = typer.Argument(..., help="Document id or url id."),
    share_id: str | None = typer.Option(None, help="Share id override."),
) -> None:
    with _get_client(ctx) as client:
        _emit(client.documents.info(id=id, share_id=share_id))


@common_app.command("doc-show")
def document_show(
    ctx: typer.Context,
    id: str = typer.Argument(..., help="Document id or url id."),
    share_id: str | None = typer.Option(None, help="Share id override."),
) -> None:
    with _get_client(ctx) as client:
        response = client.documents.info(id=id, share_id=share_id)
        if response.data is None or response.data.text is None:
            typer.echo("Document has no markdown body.", err=True)
            raise typer.Exit(code=1)
        _render_markdown(response.data.text)


@common_app.command("doc-create")
def document_create(
    ctx: typer.Context,
    title: str = typer.Argument(..., help="Document title."),
    text: str = typer.Option("", help="Markdown body."),
    collection_id: str | None = typer.Option(None, help="Collection to publish into."),
    parent_document_id: str | None = typer.Option(None, help="Parent document id."),
    publish: bool = typer.Option(False, help="Publish immediately."),
    icon: str | None = typer.Option(None, help="Document icon."),
    color: str | None = typer.Option(None, help="Document color."),
    template_id: str | None = typer.Option(None, help="Template id."),
    full_width: bool | None = typer.Option(None, help="Display in full width."),
) -> None:
    with _get_client(ctx) as client:
        _emit(
            client.documents.create(
                title=title,
                text=text,
                collection_id=collection_id,
                parent_document_id=parent_document_id,
                publish=publish,
                icon=icon,
                color=color,
                template_id=template_id,
                full_width=full_width,
            )
        )


@common_app.command("doc-update")
def document_update(
    ctx: typer.Context,
    id: str = typer.Argument(..., help="Document id or url id."),
    title: str | None = typer.Option(None, help="New title."),
    text: str | None = typer.Option(None, help="New markdown body."),
    publish: bool | None = typer.Option(None, help="Publish the document."),
    collection_id: str | None = typer.Option(None, help="Move into a collection."),
    template_id: str | None = typer.Option(None, help="Template id."),
    icon: str | None = typer.Option(None, help="Document icon."),
    color: str | None = typer.Option(None, help="Document color."),
    full_width: bool | None = typer.Option(None, help="Display in full width."),
) -> None:
    with _get_client(ctx) as client:
        payload = _compact_kwargs(
            id=id,
            title=title,
            text=text,
            publish=publish,
            collection_id=collection_id,
            template_id=template_id,
            icon=icon,
            color=color,
            full_width=full_width,
        )
        _emit(client.documents.update(**payload))


@common_app.command("collections")
def collections_list(
    ctx: typer.Context,
    query: str | None = typer.Option(None, help="Filter by collection name."),
    limit: int | None = typer.Option(None, help="Maximum number of results."),
    offset: int | None = typer.Option(None, help="Pagination offset."),
) -> None:
    with _get_client(ctx) as client:
        payload = _compact_kwargs(query=query, limit=limit, offset=offset)
        _emit(client.collections.list(**payload))


@common_app.command("collection-create")
def collection_create(
    ctx: typer.Context,
    name: str = typer.Argument(..., help="Collection name."),
    description: str | None = typer.Option(None, help="Collection description."),
    permission: Annotated[
        Permission | None,
        typer.Option(help="Default collection permission."),
    ] = None,
    icon: str | None = typer.Option(None, help="Collection icon."),
    color: str | None = typer.Option(None, help="Collection color."),
    sharing: bool | None = typer.Option(None, help="Allow public sharing."),
) -> None:
    with _get_client(ctx) as client:
        payload = _compact_kwargs(
            name=name,
            description=description,
            permission=permission,
            icon=icon,
            color=color,
            sharing=sharing,
        )
        _emit(client.collections.create(**payload))


@common_app.command("share-create")
def share_create(
    ctx: typer.Context,
    document_id: str = typer.Argument(..., help="Document id."),
) -> None:
    with _get_client(ctx) as client:
        _emit(client.shares.create(document_id=document_id))


@common_app.command("share-update")
def share_update(
    ctx: typer.Context,
    id: str = typer.Argument(..., help="Share id."),
    published: bool = typer.Option(..., "--published/--unpublished", help="Share visibility."),
) -> None:
    with _get_client(ctx) as client:
        _emit(client.shares.update(id=id, published=published))


@common_app.command("templates")
def templates_list(
    ctx: typer.Context,
    collection_id: str | None = typer.Option(None, help="Filter to a collection."),
    limit: int | None = typer.Option(None, help="Maximum number of results."),
    offset: int | None = typer.Option(None, help="Pagination offset."),
) -> None:
    with _get_client(ctx) as client:
        payload = _compact_kwargs(collection_id=collection_id, limit=limit, offset=offset)
        _emit(client.templates.list(**payload))


@common_app.command("template-info")
def template_info(
    ctx: typer.Context,
    id: str = typer.Argument(..., help="Template id or url id."),
) -> None:
    with _get_client(ctx) as client:
        _emit(client.templates.info(id=id))


@common_app.command("template-create")
def template_create(
    ctx: typer.Context,
    title: str = typer.Argument(..., help="Template title."),
    data: str = typer.Option(..., help="Template body as a JSON object string."),
    collection_id: str | None = typer.Option(None, help="Collection id."),
    icon: str | None = typer.Option(None, help="Template icon."),
    color: str | None = typer.Option(None, help="Template color."),
) -> None:
    with _get_client(ctx) as client:
        payload = _compact_kwargs(
            title=title,
            data=_parse_payload(data),
            collection_id=collection_id,
            icon=icon,
            color=color,
        )
        _emit(client.templates.create(**payload))


_add_group("auth", "Authentication methods.", ["info", "config"])
_add_group("attachments", "Attachment methods.", ["create", "redirect", "delete"])
_add_group("comments", "Comment methods.", ["create", "info", "update", "delete", "list"])
_add_group(
    "collections",
    "Collection methods.",
    [
        "info",
        "documents",
        "list",
        "create",
        "update",
        "memberships",
        "group_memberships",
        "delete",
        "export",
        "export_all",
    ],
)
_add_group(
    "data_attributes",
    "Data attribute methods.",
    ["info", "list", "create", "update", "delete"],
)
_add_group(
    "documents",
    "Document methods.",
    [
        "info",
        "export",
        "list",
        "documents",
        "drafts",
        "viewed",
        "answer_question",
        "search_titles",
        "search",
        "create",
        "update",
        "templatize",
        "unpublish",
        "move",
        "archive",
        "restore",
        "delete",
        "users",
        "memberships",
        "add_user",
        "remove_user",
        "archived",
        "deleted",
        "duplicate",
        "add_group",
        "remove_group",
        "group_memberships",
        "empty_trash",
    ],
)
_add_group("events", "Event methods.", ["list"])
_add_group("file_operations", "File operation methods.", ["info", "delete", "redirect", "list"])
_add_group(
    "groups",
    "Group methods.",
    ["info", "list", "create", "update", "delete", "memberships", "add_user", "remove_user"],
)
_add_group(
    "oauth_authentications",
    "OAuth authentication methods.",
    ["list", "delete"],
)
_add_group(
    "oauth_clients",
    "OAuth client methods.",
    ["info", "list", "create", "update", "rotate_secret", "delete"],
)
_add_group("revisions", "Revision methods.", ["info", "list"])
_add_group("shares", "Share methods.", ["info", "list", "create", "update", "revoke"])
_add_group("stars", "Star methods.", ["create", "list", "update", "delete"])
_add_group(
    "users",
    "User methods.",
    ["invite", "info", "list", "update", "update_role", "suspend", "activate", "delete"],
)
_add_group(
    "templates",
    "Template methods.",
    ["create", "list", "info", "update", "delete", "restore", "duplicate"],
)
_add_group("views", "View methods.", ["list", "create"])
app.add_typer(common_app, name="common")
