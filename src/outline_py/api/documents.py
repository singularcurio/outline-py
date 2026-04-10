from __future__ import annotations

from outline_py.core.http import BaseAPI, drop_none
from outline_py.models import (
    AnswerQuestionResponse,
    ApiResponse,
    DataAttributeValue,
    Document,
    DocumentGroupMembershipsData,
    DocumentsData,
    MembershipsData,
    MoveData,
    NavigationNode,
    Permission,
    SearchMatch,
    Template,
    TextEditMode,
    User,
)


class DocumentsAPI(BaseAPI):
    def info(self, *, id: str | None = None, share_id: str | None = None) -> ApiResponse[Document]:
        return self._post(
            "documents.info",
            ApiResponse[Document],
            payload=drop_none({"id": id, "shareId": share_id}),
        )

    def export(
        self,
        *,
        id: str,
        paper_size: str | None = None,
        signed_urls: int | None = None,
        include_child_documents: bool | None = None,
    ) -> ApiResponse[str]:
        payload = drop_none(
            {
                "id": id,
                "paperSize": paper_size,
                "signedUrls": signed_urls,
                "includeChildDocuments": include_child_documents,
            }
        )
        return self._post("documents.export", ApiResponse[str], payload=payload)

    def list(
        self,
        *,
        collection_id: str | None = None,
        user_id: str | None = None,
        backlink_document_id: str | None = None,
        parent_document_id: str | None = None,
        status_filter: list[str] | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Document]]:
        payload = drop_none(
            {
                "collectionId": collection_id,
                "userId": user_id,
                "backlinkDocumentId": backlink_document_id,
                "parentDocumentId": parent_document_id,
                "statusFilter": status_filter,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("documents.list", ApiResponse[list[Document]], payload=payload)

    def documents(self, *, id: str) -> ApiResponse[NavigationNode]:
        return self._post("documents.documents", ApiResponse[NavigationNode], payload={"id": id})

    def drafts(
        self,
        *,
        collection_id: str | None = None,
        date_filter: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Document]]:
        payload = drop_none(
            {
                "collectionId": collection_id,
                "dateFilter": date_filter,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("documents.drafts", ApiResponse[list[Document]], payload=payload)

    def viewed(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Document]]:
        payload = drop_none(
            {"offset": offset, "limit": limit, "sort": sort, "direction": direction}
        )
        return self._post("documents.viewed", ApiResponse[list[Document]], payload=payload)

    def answer_question(
        self,
        *,
        query: str,
        user_id: str | None = None,
        collection_id: str | None = None,
        document_id: str | None = None,
        status_filter: str | None = None,
        date_filter: str | None = None,
    ) -> AnswerQuestionResponse:
        payload = drop_none(
            {
                "query": query,
                "userId": user_id,
                "collectionId": collection_id,
                "documentId": document_id,
                "statusFilter": status_filter,
                "dateFilter": date_filter,
            }
        )
        return self._post("documents.answerQuestion", AnswerQuestionResponse, payload=payload)

    def search_titles(
        self,
        *,
        query: str,
        collection_id: str | None = None,
        user_id: str | None = None,
        document_id: str | None = None,
        status_filter: list[str] | None = None,
        date_filter: str | None = None,
        share_id: str | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Document]]:
        payload = drop_none(
            {
                "query": query,
                "collectionId": collection_id,
                "userId": user_id,
                "documentId": document_id,
                "statusFilter": status_filter,
                "dateFilter": date_filter,
                "shareId": share_id,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("documents.search_titles", ApiResponse[list[Document]], payload=payload)

    def search(
        self,
        *,
        query: str,
        user_id: str | None = None,
        collection_id: str | None = None,
        document_id: str | None = None,
        status_filter: list[str] | None = None,
        date_filter: str | None = None,
        share_id: str | None = None,
        snippet_min_words: int | None = None,
        snippet_max_words: int | None = None,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[SearchMatch]]:
        payload = drop_none(
            {
                "query": query,
                "userId": user_id,
                "collectionId": collection_id,
                "documentId": document_id,
                "statusFilter": status_filter,
                "dateFilter": date_filter,
                "shareId": share_id,
                "snippetMinWords": snippet_min_words,
                "snippetMaxWords": snippet_max_words,
                "offset": offset,
                "limit": limit,
                "sort": sort,
                "direction": direction,
            }
        )
        return self._post("documents.search", ApiResponse[list[SearchMatch]], payload=payload)

    def create(
        self,
        *,
        title: str | None = None,
        text: str | None = None,
        id: str | None = None,
        icon: str | None = None,
        color: str | None = None,
        collection_id: str | None = None,
        parent_document_id: str | None = None,
        template_id: str | None = None,
        publish: bool | None = None,
        full_width: bool | None = None,
        created_at: str | None = None,
        data_attributes: list[DataAttributeValue] | None = None,
    ) -> ApiResponse[Document]:
        payload = drop_none(
            {
                "id": id,
                "title": title,
                "text": text,
                "icon": icon,
                "color": color,
                "collectionId": collection_id,
                "parentDocumentId": parent_document_id,
                "templateId": template_id,
                "publish": publish,
                "fullWidth": full_width,
                "createdAt": created_at,
                "dataAttributes": [
                    item.model_dump(by_alias=True, exclude_none=True) for item in data_attributes
                ]
                if data_attributes
                else None,
            }
        )
        return self._post("documents.create", ApiResponse[Document], payload=payload)

    def update(
        self,
        *,
        id: str,
        title: str | None = None,
        text: str | None = None,
        icon: str | None = None,
        color: str | None = None,
        full_width: bool | None = None,
        template_id: str | None = None,
        collection_id: str | None = None,
        insights_enabled: bool | None = None,
        edit_mode: TextEditMode | None = None,
        publish: bool | None = None,
        data_attributes: list[DataAttributeValue] | None = None,
    ) -> ApiResponse[Document]:
        payload = drop_none(
            {
                "id": id,
                "title": title,
                "text": text,
                "icon": icon,
                "color": color,
                "fullWidth": full_width,
                "templateId": template_id,
                "collectionId": collection_id,
                "insightsEnabled": insights_enabled,
                "editMode": edit_mode.value if edit_mode else None,
                "publish": publish,
                "dataAttributes": [
                    item.model_dump(by_alias=True, exclude_none=True) for item in data_attributes
                ]
                if data_attributes
                else None,
            }
        )
        return self._post("documents.update", ApiResponse[Document], payload=payload)

    def templatize(
        self,
        *,
        id: str,
        publish: bool,
        collection_id: str | None = None,
    ) -> ApiResponse[Template]:
        payload = drop_none({"id": id, "publish": publish, "collectionId": collection_id})
        return self._post("documents.templatize", ApiResponse[Template], payload=payload)

    def unpublish(self, *, id: str, detach: bool | None = None) -> ApiResponse[Document]:
        payload = drop_none({"id": id, "detach": detach})
        return self._post("documents.unpublish", ApiResponse[Document], payload=payload)

    def move(
        self,
        *,
        id: str,
        collection_id: str | None = None,
        parent_document_id: str | None = None,
        index: int | None = None,
    ) -> ApiResponse[MoveData]:
        payload = drop_none(
            {
                "id": id,
                "collectionId": collection_id,
                "parentDocumentId": parent_document_id,
                "index": index,
            }
        )
        return self._post("documents.move", ApiResponse[MoveData], payload=payload)

    def archive(self, *, id: str) -> ApiResponse[Document]:
        return self._post("documents.archive", ApiResponse[Document], payload={"id": id})

    def restore(
        self,
        *,
        id: str,
        collection_id: str | None = None,
        revision_id: str | None = None,
    ) -> ApiResponse[Document]:
        payload = drop_none({"id": id, "collectionId": collection_id, "revisionId": revision_id})
        return self._post("documents.restore", ApiResponse[Document], payload=payload)

    def delete(self, *, id: str, permanent: bool | None = None) -> ApiResponse[None]:
        payload = drop_none({"id": id, "permanent": permanent})
        return self._post("documents.delete", ApiResponse[None], payload=payload)

    def users(
        self,
        *,
        id: str,
        query: str | None = None,
        user_id: str | None = None,
    ) -> ApiResponse[list[User]]:
        payload = drop_none({"id": id, "query": query, "userId": user_id})
        return self._post("documents.users", ApiResponse[list[User]], payload=payload)

    def memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        permission: Permission | None = None,
    ) -> ApiResponse[MembershipsData]:
        payload = drop_none(
            {"id": id, "query": query, "permission": permission.value if permission else None}
        )
        return self._post("documents.memberships", ApiResponse[MembershipsData], payload=payload)

    def add_user(
        self,
        *,
        id: str,
        user_id: str,
        permission: Permission | None = None,
    ) -> ApiResponse[MembershipsData]:
        payload = drop_none(
            {"id": id, "userId": user_id, "permission": permission.value if permission else None}
        )
        return self._post("documents.add_user", ApiResponse[MembershipsData], payload=payload)

    def remove_user(self, *, id: str, user_id: str) -> ApiResponse[None]:
        return self._post(
            "documents.remove_user",
            ApiResponse[None],
            payload={"id": id, "userId": user_id},
        )

    def archived(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Document]]:
        payload = drop_none(
            {"offset": offset, "limit": limit, "sort": sort, "direction": direction}
        )
        return self._post("documents.archived", ApiResponse[list[Document]], payload=payload)

    def deleted(
        self,
        *,
        offset: int | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
    ) -> ApiResponse[list[Document]]:
        payload = drop_none(
            {"offset": offset, "limit": limit, "sort": sort, "direction": direction}
        )
        return self._post("documents.deleted", ApiResponse[list[Document]], payload=payload)

    def duplicate(
        self,
        *,
        id: str,
        title: str | None = None,
        recursive: bool | None = None,
        publish: bool | None = None,
        collection_id: str | None = None,
        parent_document_id: str | None = None,
    ) -> ApiResponse[DocumentsData]:
        payload = drop_none(
            {
                "id": id,
                "title": title,
                "recursive": recursive,
                "publish": publish,
                "collectionId": collection_id,
                "parentDocumentId": parent_document_id,
            }
        )
        return self._post("documents.duplicate", ApiResponse[DocumentsData], payload=payload)

    def add_group(
        self,
        *,
        id: str,
        group_id: str,
        permission: Permission | None = None,
    ) -> ApiResponse[DocumentGroupMembershipsData]:
        payload = drop_none(
            {"id": id, "groupId": group_id, "permission": permission.value if permission else None}
        )
        return self._post(
            "documents.add_group",
            ApiResponse[DocumentGroupMembershipsData],
            payload=payload,
        )

    def remove_group(self, *, id: str, group_id: str) -> ApiResponse[None]:
        return self._post(
            "documents.remove_group",
            ApiResponse[None],
            payload={"id": id, "groupId": group_id},
        )

    def group_memberships(
        self,
        *,
        id: str,
        query: str | None = None,
        permission: Permission | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> ApiResponse[DocumentGroupMembershipsData]:
        payload = drop_none(
            {
                "id": id,
                "query": query,
                "permission": permission.value if permission else None,
                "offset": offset,
                "limit": limit,
            }
        )
        return self._post(
            "documents.group_memberships",
            ApiResponse[DocumentGroupMembershipsData],
            payload=payload,
        )

    def empty_trash(self) -> ApiResponse[None]:
        return self._post("documents.empty_trash", ApiResponse[None])
