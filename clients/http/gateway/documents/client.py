from typing import TypedDict

from httpx import Response

from clients.http.client import HTTPClient
from clients.http.gateway.client import build_gateway_http_client


class DocumentDict(TypedDict):
    """
    Описание структуры документа.
    """

    url: str
    document: str


class GetTariffDocumentResponseDict(TypedDict):
    """
    Описание структуры ответа получения тарифа.
    """

    tariff: DocumentDict


class GetContractDocumentResponseDict(TypedDict):
    """
    Описание структуры ответа получения контракта.
    """

    contract: DocumentDict


class DocumentsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/documents сервиса http-gateway.
    """

    def get_tariff_document_api(self, account_id: str) -> Response:
        """
        Получить тариф по счёту.

        :param account_id: Идентификатор счёта.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(f"/api/v1/documents/tariff-document/{account_id}")

    def get_contract_document_api(self, account_id: str) -> Response:
        """
        Получить контракт по счёту.

        :param account_id: Идентификатор счёта.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(f"/api/v1/documents/contract-document/{account_id}")

    def get_tariff_document(self, account_id: str) -> GetTariffDocumentResponseDict:
        """
        Получить тариф по счёту и вернуть разобранный JSON.

        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом tariff.
        """
        response = self.get_tariff_document_api(account_id)
        return response.json()

    def get_contract_document(self, account_id: str) -> GetContractDocumentResponseDict:
        """
        Получить контракт по счёту и вернуть разобранный JSON.

        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом contract.
        """
        response = self.get_contract_document_api(account_id)
        return response.json()


def build_documents_gateway_http_client() -> DocumentsGatewayHTTPClient:
    """
    Функция создаёт экземпляр DocumentsGatewayHTTPClient с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию DocumentsGatewayHTTPClient.
    """
    return DocumentsGatewayHTTPClient(client=build_gateway_http_client())
