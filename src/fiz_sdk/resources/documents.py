import builtins
from collections.abc import Iterator

from .._compat import Unpack
from ..generated.schemas import (
    CreateProposalDto,
    CreateTransportDocumentDto,
    CreateWorkingDocumentDto,
    DeleteProposalResponseDto,
    DownloadProposalPdfResponseDto,
    DownloadTransportDocumentPdfResponseDto,
    DownloadWorkingDocumentPdfResponseDto,
    IssueTransportDocumentDto,
    ProposalResponseDto,
    ProposalsControllerFindAllQuery,
    ProposalsControllerGetPdfQuery,
    TransportDocumentResponseDto,
    TransportDocumentsControllerFindAllQuery,
    TransportDocumentsControllerGetPdfQuery,
    UpdateTransportDocumentDto,
    WorkingDocumentResponseDto,
    WorkingDocumentsControllerFindAllQuery,
    WorkingDocumentsControllerGetPdfQuery,
)
from ..options import RequestOptions
from ..pagination import DEFAULT_PAGE_SIZE, paginate_by_offset
from ._base import Resource, require_url


class Proposals(Resource):
    """Pro formas: numbered at creation, never reported to the AT, no fiscal effect."""

    def create(
        self, body: CreateProposalDto, **options: Unpack[RequestOptions]
    ) -> ProposalResponseDto:
        return self._client.call("ProposalsController_create", body=body, **options)

    def list(
        self,
        query: ProposalsControllerFindAllQuery | None = None,
        **options: Unpack[RequestOptions],
    ) -> builtins.list[ProposalResponseDto]:
        return self._client.call("ProposalsController_findAll", query=query, **options)

    def list_all(
        self,
        query: ProposalsControllerFindAllQuery | None = None,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
        **options: Unpack[RequestOptions],
    ) -> Iterator[ProposalResponseDto]:
        return paginate_by_offset(lambda page: self.list(page, **options), query, page_size)

    def retrieve(self, id: str, **options: Unpack[RequestOptions]) -> ProposalResponseDto:
        return self._client.call("ProposalsController_findOne", path={"id": id}, **options)

    def delete(self, id: str, **options: Unpack[RequestOptions]) -> DeleteProposalResponseDto:
        return self._client.call("ProposalsController_delete", path={"id": id}, **options)

    def cancel(self, id: str, **options: Unpack[RequestOptions]) -> ProposalResponseDto:
        return self._client.call("ProposalsController_cancel", path={"id": id}, **options)

    def pdf(
        self,
        id: str,
        query: ProposalsControllerGetPdfQuery | None = None,
        **options: Unpack[RequestOptions],
    ) -> DownloadProposalPdfResponseDto:
        return self._client.call(
            "ProposalsController_getPdf", path={"id": id}, query=query, **options
        )

    def download_pdf(
        self,
        id: str,
        query: ProposalsControllerGetPdfQuery | None = None,
        **options: Unpack[RequestOptions],
    ) -> bytes:
        file = self.pdf(id, query, **options)
        return self._client.download(
            require_url(file.get("url"), id), timeout=options.get("timeout")
        )


class TransportDocuments(Resource):
    """Transport documents (guias de transporte: GR, GT, GA, GC, GD)."""

    def create(
        self, body: CreateTransportDocumentDto, **options: Unpack[RequestOptions]
    ) -> TransportDocumentResponseDto:
        """Creates a draft. `movementStartTime` must be in the future."""
        return self._client.call("TransportDocumentsController_create", body=body, **options)

    def list(
        self,
        query: TransportDocumentsControllerFindAllQuery | None = None,
        **options: Unpack[RequestOptions],
    ) -> builtins.list[TransportDocumentResponseDto]:
        return self._client.call("TransportDocumentsController_findAll", query=query, **options)

    def list_all(
        self,
        query: TransportDocumentsControllerFindAllQuery | None = None,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
        **options: Unpack[RequestOptions],
    ) -> Iterator[TransportDocumentResponseDto]:
        return paginate_by_offset(lambda page: self.list(page, **options), query, page_size)

    def retrieve(self, id: str, **options: Unpack[RequestOptions]) -> TransportDocumentResponseDto:
        return self._client.call("TransportDocumentsController_findOne", path={"id": id}, **options)

    def update(
        self, id: str, body: UpdateTransportDocumentDto, **options: Unpack[RequestOptions]
    ) -> TransportDocumentResponseDto:
        return self._client.call(
            "TransportDocumentsController_update", path={"id": id}, body=body, **options
        )

    def delete(self, id: str, **options: Unpack[RequestOptions]) -> TransportDocumentResponseDto:
        return self._client.call("TransportDocumentsController_delete", path={"id": id}, **options)

    def issue(
        self,
        id: str,
        body: IssueTransportDocumentDto | None = None,
        **options: Unpack[RequestOptions],
    ) -> TransportDocumentResponseDto:
        """Issues the document and reports it to the AT. **Fiscal and irreversible.**"""
        return self._client.call(
            "TransportDocumentsController_issue",
            path={"id": id},
            body=body if body is not None else {},
            **options,
        )

    def cancel(self, id: str, **options: Unpack[RequestOptions]) -> TransportDocumentResponseDto:
        """Cancels an issued document at the AT. **Fiscal and irreversible.**"""
        return self._client.call("TransportDocumentsController_cancel", path={"id": id}, **options)

    def pdf(
        self,
        id: str,
        query: TransportDocumentsControllerGetPdfQuery | None = None,
        **options: Unpack[RequestOptions],
    ) -> DownloadTransportDocumentPdfResponseDto:
        return self._client.call(
            "TransportDocumentsController_getPdf", path={"id": id}, query=query, **options
        )

    def download_pdf(
        self,
        id: str,
        query: TransportDocumentsControllerGetPdfQuery | None = None,
        **options: Unpack[RequestOptions],
    ) -> bytes:
        file = self.pdf(id, query, **options)
        return self._client.download(
            require_url(file.get("url"), id), timeout=options.get("timeout")
        )


class WorkingDocuments(Resource):
    """Working documents: table checks (CM, consulta de mesa), the bill shown to the customer
    to check before the invoice. Created as drafts (no fiscal effect); issuing numbers the
    document and reports it to the AT. A table check is not an invoice: when the customer
    pays, issue the invoice with `invoices.create` and `invoices.issue`."""

    def create(
        self, body: CreateWorkingDocumentDto, **options: Unpack[RequestOptions]
    ) -> WorkingDocumentResponseDto:
        """Creates a draft. Not reported to the AT until `issue`."""
        return self._client.call("WorkingDocumentsController_create", body=body, **options)

    def list(
        self,
        query: WorkingDocumentsControllerFindAllQuery | None = None,
        **options: Unpack[RequestOptions],
    ) -> builtins.list[WorkingDocumentResponseDto]:
        return self._client.call("WorkingDocumentsController_findAll", query=query, **options)

    def list_all(
        self,
        query: WorkingDocumentsControllerFindAllQuery | None = None,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
        **options: Unpack[RequestOptions],
    ) -> Iterator[WorkingDocumentResponseDto]:
        return paginate_by_offset(lambda page: self.list(page, **options), query, page_size)

    def retrieve(self, id: str, **options: Unpack[RequestOptions]) -> WorkingDocumentResponseDto:
        return self._client.call("WorkingDocumentsController_findOne", path={"id": id}, **options)

    def issue(self, id: str, **options: Unpack[RequestOptions]) -> WorkingDocumentResponseDto:
        """Issues a draft: numbers it, adds the ATCUD and QR code and reports it to the AT.
        **Fiscal and irreversible** (with a production key).

        When the AT is not reached cleanly the API answers 502
        (`AT_WORKING_DOCUMENT_SYNC_FAILED`): with `at_outcome` `REFUSED` the AT refused it and
        the document is still a draft, so fix the cause (`at_code`, `at_message`) and call
        `issue` again; with `at_outcome` `UNKNOWN`, or none, the AT may have registered it, so
        do not issue again and contact FIZ support with the error's `request_id`. A series busy
        with another issue answers 429 (`RESOURCE_LOCKED`): nothing was issued, call `issue`
        again. Either retry needs a new Idempotency-Key, which every call gets unless you pass
        your own `idempotency_key`."""
        return self._client.call("WorkingDocumentsController_issue", path={"id": id}, **options)

    def cancel(self, id: str, **options: Unpack[RequestOptions]) -> WorkingDocumentResponseDto:
        """Cancels an issued document and reports it to the AT. **Fiscal and irreversible.**"""
        return self._client.call("WorkingDocumentsController_cancel", path={"id": id}, **options)

    def pdf(
        self,
        id: str,
        query: WorkingDocumentsControllerGetPdfQuery | None = None,
        **options: Unpack[RequestOptions],
    ) -> DownloadWorkingDocumentPdfResponseDto:
        """Link to the document's PDF (A4). Use `download_pdf` for the bytes."""
        return self._client.call(
            "WorkingDocumentsController_getPdf", path={"id": id}, query=query, **options
        )

    def download_pdf(
        self,
        id: str,
        query: WorkingDocumentsControllerGetPdfQuery | None = None,
        **options: Unpack[RequestOptions],
    ) -> bytes:
        file = self.pdf(id, query, **options)
        return self._client.download(
            require_url(file.get("url"), id), timeout=options.get("timeout")
        )
