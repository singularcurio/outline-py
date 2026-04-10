from __future__ import annotations

import httpx
import pytest

from outline_py.client import (
    AsyncOutlineClient,
    OutlineClient,
    OutlineRateLimitError,
)


def test_auth_info_sends_expected_request() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "POST"
        assert str(request.url) == "https://example.com/api/auth.info"
        assert request.headers["authorization"] == "Bearer secret"
        assert request.headers["content-type"] == "application/json"
        assert request.content == b"{}"
        return httpx.Response(
            200,
            json={
                "data": {
                    "user": {"id": "user-1", "name": "Jane Doe"},
                    "team": {"id": "team-1", "name": "Acme"},
                }
            },
        )

    transport = httpx.MockTransport(handler)
    client = OutlineClient(
        api_key="secret",
        base_url="https://example.com/api",
        transport=transport,
    )

    response = client.auth.info()

    assert response.data is not None
    assert response.data.user is not None
    assert response.data.user.name == "Jane Doe"
    assert response.data.team is not None
    assert response.data.team.name == "Acme"


def test_documents_search_parses_matches() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/documents.search"
        assert request.content == b'{"query":"policy","limit":5}'
        return httpx.Response(
            200,
            json={
                "data": [
                    {
                        "context": "Hiring policy excerpt",
                        "ranking": 1.5,
                        "document": {"id": "doc-1", "title": "Hiring Policy"},
                    }
                ],
                "pagination": {"offset": 0, "limit": 5},
            },
        )

    client = OutlineClient(
        api_key="secret",
        base_url="https://example.com/api",
        transport=httpx.MockTransport(handler),
    )

    response = client.documents.search(query="policy", limit=5)

    assert response.data is not None
    assert response.data[0].context == "Hiring policy excerpt"
    assert response.data[0].document is not None
    assert response.data[0].document.title == "Hiring Policy"
    assert response.pagination is not None
    assert response.pagination.limit == 5


def test_rate_limit_error_exposes_retry_after() -> None:
    def handler(_: httpx.Request) -> httpx.Response:
        return httpx.Response(
            429,
            headers={"Retry-After": "12"},
            json={"error": "rate_limit_exceeded", "status": 429},
        )

    client = OutlineClient(
        api_key="secret",
        base_url="https://example.com/api",
        transport=httpx.MockTransport(handler),
    )

    with pytest.raises(OutlineRateLimitError) as exc_info:
        client.auth.info()

    assert exc_info.value.retry_after == 12
    assert exc_info.value.error == "rate_limit_exceeded"


def test_attachments_create_parses_upload_response() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/attachments.create"
        assert request.content == (
            b'{"name":"image.png","contentType":"image/png","size":1234,"documentId":"doc-1"}'
        )
        return httpx.Response(
            200,
            json={
                "data": {
                    "maxUploadSize": 10000,
                    "uploadUrl": "https://upload.example",
                    "form": {"key": "value"},
                    "attachment": {
                        "name": "image.png",
                        "contentType": "image/png",
                        "size": 1234,
                        "documentId": "doc-1",
                    },
                }
            },
        )

    client = OutlineClient(
        api_key="secret",
        base_url="https://example.com/api",
        transport=httpx.MockTransport(handler),
    )

    response = client.attachments.create(
        name="image.png",
        content_type="image/png",
        size=1234,
        document_id="doc-1",
    )

    assert response.data is not None
    assert response.data.upload_url == "https://upload.example"
    assert response.data.attachment is not None
    assert response.data.attachment.document_id == "doc-1"


@pytest.mark.anyio
async def test_async_client_uses_same_grouped_surface() -> None:
    async def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "POST"
        assert request.url.path == "/api/documents.search"
        return httpx.Response(
            200,
            json={
                "data": [
                    {
                        "context": "Async result",
                        "ranking": 2.0,
                        "document": {"id": "doc-async", "title": "Async Policy"},
                    }
                ]
            },
        )

    client = AsyncOutlineClient(
        api_key="secret",
        base_url="https://example.com/api",
        transport=httpx.MockTransport(handler),
    )

    response = await client.documents.search(query="policy")

    assert response.data is not None
    assert response.data[0].document is not None
    assert response.data[0].document.title == "Async Policy"

    await client.aclose()
