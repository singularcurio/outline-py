from __future__ import annotations

from datetime import datetime

from outline_py.models.base import OutlineModel
from outline_py.models.collections import Collection, CollectionGroupMembership, Group
from outline_py.models.users import User


class DataAttributeValue(OutlineModel):
    data_attribute_id: str
    value: str | bool | float | int


class DocumentDataAttribute(OutlineModel):
    data_attribute_id: str | None = None
    value: str | bool | float | int | None = None
    updated_at: datetime | None = None


class Document(OutlineModel):
    id: str | None = None
    collection_id: str | None = None
    parent_document_id: str | None = None
    title: str | None = None
    full_width: bool | None = None
    emoji: str | None = None
    text: str | None = None
    url_id: str | None = None
    collaborators: list[User] | None = None
    pinned: bool | None = None
    template_id: str | None = None
    revision: int | None = None
    created_at: datetime | None = None
    created_by: User | None = None
    updated_at: datetime | None = None
    updated_by: User | None = None
    published_at: datetime | None = None
    data_attributes: list[DocumentDataAttribute] | None = None
    archived_at: datetime | None = None
    deleted_at: datetime | None = None


class SearchResult(OutlineModel):
    id: str | None = None
    query: str | None = None
    answer: str | None = None
    source: str | None = None
    created_at: datetime | None = None


class SearchMatch(OutlineModel):
    context: str | None = None
    ranking: float | None = None
    document: Document | None = None


class AnswerQuestionResponse(OutlineModel):
    documents: list[Document] | None = None
    policies: list[object] | None = None
    search: SearchResult | None = None


class DocumentsData(OutlineModel):
    documents: list[Document] | None = None


class MoveData(OutlineModel):
    documents: list[Document] | None = None
    collections: list[Collection] | None = None


class DocumentGroupMembershipsData(OutlineModel):
    groups: list[Group] | None = None
    group_memberships: list[CollectionGroupMembership] | None = None
