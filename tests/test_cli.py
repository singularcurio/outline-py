from __future__ import annotations

from typer.testing import CliRunner

from outline_py import cli


def test_documents_search_command_uses_snake_case_payload(monkeypatch) -> None:
    runner = CliRunner()
    captured: dict[str, object] = {}

    class FakeDocumentsAPI:
        def search(self, **payload: object) -> object:
            captured["payload"] = payload

            class Response:
                def model_dump(self, **_: object) -> dict[str, object]:
                    return {"ok": True, "payload": payload}

            return Response()

    class FakeClient:
        def __init__(self, *, api_key: str | None, base_url: str, timeout: float) -> None:
            captured["api_key"] = api_key
            captured["base_url"] = base_url
            captured["timeout"] = timeout
            self.documents = FakeDocumentsAPI()

        def __enter__(self) -> FakeClient:
            return self

        def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
            return None

    monkeypatch.setattr(cli, "OutlineClient", FakeClient)

    result = runner.invoke(
        cli.app,
        [
            "--api-key",
            "secret",
            "--base-url",
            "https://outline.example/api",
            "documents",
            "search",
            "--payload",
            '{"query":"policy","snippet_min_words":15}',
        ],
    )

    assert result.exit_code == 0
    assert captured["api_key"] == "secret"
    assert captured["base_url"] == "https://outline.example/api"
    assert captured["timeout"] == 30.0
    assert captured["payload"] == {"query": "policy", "snippet_min_words": 15}
    assert '"snippet_min_words": 15' in result.stdout


def test_invalid_payload_fails_fast() -> None:
    runner = CliRunner()

    result = runner.invoke(
        cli.app,
        ["auth", "info", "--payload", "[1, 2, 3]"],
    )

    assert result.exit_code != 0
    assert "Payload must decode to a JSON object." in result.stderr


def test_new_group_is_available_via_cli(monkeypatch) -> None:
    runner = CliRunner()

    class FakeAttachmentsAPI:
        def delete(self, **payload: object) -> object:
            class Response:
                def model_dump(self, **_: object) -> dict[str, object]:
                    return {"ok": True, "payload": payload}

            return Response()

    class FakeClient:
        def __init__(self, *, api_key: str | None, base_url: str, timeout: float) -> None:
            self.attachments = FakeAttachmentsAPI()

        def __enter__(self) -> FakeClient:
            return self

        def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
            return None

    monkeypatch.setattr(cli, "OutlineClient", FakeClient)

    result = runner.invoke(
        cli.app,
        ["attachments", "delete", "--payload", '{"id":"att-1"}'],
    )

    assert result.exit_code == 0
    assert '"id": "att-1"' in result.stdout


def test_common_search_command_uses_typed_options(monkeypatch) -> None:
    runner = CliRunner()
    captured: dict[str, object] = {}

    class FakeDocumentsAPI:
        def search(self, **payload: object) -> object:
            captured["payload"] = payload

            class Response:
                def model_dump(self, **_: object) -> dict[str, object]:
                    return {"ok": True, "payload": payload}

            return Response()

    class FakeAuthAPI:
        def info(self) -> object:
            class Response:
                def model_dump(self, **_: object) -> dict[str, object]:
                    return {"ok": True}

            return Response()

    class FakeTemplatesAPI:
        def list(self, **payload: object) -> object:
            class Response:
                def model_dump(self, **_: object) -> dict[str, object]:
                    return {"ok": True, "payload": payload}

            return Response()

    class FakeCollectionsAPI:
        def list(self, **payload: object) -> object:
            class Response:
                def model_dump(self, **_: object) -> dict[str, object]:
                    return {"ok": True, "payload": payload}

            return Response()

        def create(self, **payload: object) -> object:
            class Response:
                def model_dump(self, **_: object) -> dict[str, object]:
                    return {"ok": True, "payload": payload}

            return Response()

    class FakeSharesAPI:
        def create(self, **payload: object) -> object:
            class Response:
                def model_dump(self, **_: object) -> dict[str, object]:
                    return {"ok": True, "payload": payload}

            return Response()

        def update(self, **payload: object) -> object:
            class Response:
                def model_dump(self, **_: object) -> dict[str, object]:
                    return {"ok": True, "payload": payload}

            return Response()

    class FakeClient:
        def __init__(self, *, api_key: str | None, base_url: str, timeout: float) -> None:
            self.documents = FakeDocumentsAPI()
            self.auth = FakeAuthAPI()
            self.templates = FakeTemplatesAPI()
            self.collections = FakeCollectionsAPI()
            self.shares = FakeSharesAPI()

        def __enter__(self) -> FakeClient:
            return self

        def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
            return None

    monkeypatch.setattr(cli, "OutlineClient", FakeClient)

    result = runner.invoke(
        cli.app,
        [
            "common",
            "search",
            "policy",
            "--limit",
            "5",
            "--collection-id",
            "col-1",
        ],
    )

    assert result.exit_code == 0
    assert captured["payload"] == {"query": "policy", "collection_id": "col-1", "limit": 5}
    assert '"query": "policy"' in result.stdout


def test_common_doc_show_renders_markdown(monkeypatch) -> None:
    runner = CliRunner()
    captured: dict[str, object] = {}

    class FakeDocumentsAPI:
        def info(self, **payload: object) -> object:
            captured["payload"] = payload

            class ResponseData:
                text = "# Title\n\nHello **world**"

            class Response:
                data = ResponseData()

            return Response()

    class FakeClient:
        def __init__(self, *, api_key: str | None, base_url: str, timeout: float) -> None:
            self.documents = FakeDocumentsAPI()

        def __enter__(self) -> FakeClient:
            return self

        def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
            return None

    rendered: list[str] = []

    def fake_render_markdown(text: str) -> None:
        rendered.append(text)

    monkeypatch.setattr(cli, "OutlineClient", FakeClient)
    monkeypatch.setattr(cli, "_render_markdown", fake_render_markdown)

    result = runner.invoke(
        cli.app,
        ["common", "doc-show", "doc-1"],
    )

    assert result.exit_code == 0
    assert captured["payload"] == {"id": "doc-1", "share_id": None}
    assert rendered == ["# Title\n\nHello **world**"]
