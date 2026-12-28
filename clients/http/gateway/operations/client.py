from typing import TypedDict

from httpx import QueryParams, Response

from clients.http.client import HTTPClient
from clients.http.gateway.client import build_gateway_http_client


class GetOperationsQueryDict(TypedDict):
    """
    Структура query-параметров для получения списка операций.
    """

    accountId: str


class GetOperationsSummaryQueryDict(TypedDict):
    """
    Структура query-параметров для получения статистики по операциям.
    """

    accountId: str


class MakeOperationRequestDict(TypedDict):
    """
    Общая структура тела запроса для создания операции.
    """

    status: str
    amount: float
    cardId: str
    accountId: str


class MakeFeeOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции комиссии.
    """


class MakeTopUpOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции пополнения.
    """


class MakeCashbackOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции кэшбэка.
    """


class MakeTransferOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции перевода.
    """


class MakePurchaseOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции покупки.
    """

    category: str


class MakeBillPaymentOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции оплаты по счёту.
    """


class MakeCashWithdrawalOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции снятия наличных.
    """


class OperationDict(TypedDict):
    """
    Описание структуры операции.
    """

    id: str
    type: str
    status: str
    amount: float
    cardId: str
    category: str
    createdAt: str
    accountId: str


class OperationReceiptDict(TypedDict):
    """
    Описание структуры чека по операции.
    """

    url: str
    document: str


class OperationsSummaryDict(TypedDict):
    """
    Описание структуры статистики по операциям.
    """

    spentAmount: float
    receivedAmount: float
    cashbackAmount: float


class GetOperationResponseDict(TypedDict):
    """
    Описание структуры ответа получения операции.
    """

    operation: OperationDict


class GetOperationReceiptResponseDict(TypedDict):
    """
    Описание структуры ответа получения чека по операции.
    """

    receipt: OperationReceiptDict


class GetOperationsResponseDict(TypedDict):
    """
    Описание структуры ответа получения списка операций.
    """

    operations: list[OperationDict]


class GetOperationsSummaryResponseDict(TypedDict):
    """
    Описание структуры ответа получения статистики по операциям.
    """

    summary: OperationsSummaryDict


class MakeFeeOperationResponseDict(TypedDict):
    """
    Описание структуры ответа создания операции комиссии.
    """

    operation: OperationDict


class MakeTopUpOperationResponseDict(TypedDict):
    """
    Описание структуры ответа создания операции пополнения.
    """

    operation: OperationDict


class MakeCashbackOperationResponseDict(TypedDict):
    """
    Описание структуры ответа создания операции кэшбэка.
    """

    operation: OperationDict


class MakeTransferOperationResponseDict(TypedDict):
    """
    Описание структуры ответа создания операции перевода.
    """

    operation: OperationDict


class MakePurchaseOperationResponseDict(TypedDict):
    """
    Описание структуры ответа создания операции покупки.
    """

    operation: OperationDict


class MakeBillPaymentOperationResponseDict(TypedDict):
    """
    Описание структуры ответа создания операции оплаты по счёту.
    """

    operation: OperationDict


class MakeCashWithdrawalOperationResponseDict(TypedDict):
    """
    Описание структуры ответа создания операции снятия наличных.
    """

    operation: OperationDict


class OperationsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/operations сервиса http-gateway.
    """

    def get_operation_api(self, operation_id: str) -> Response:
        """
        Получить информацию об операции по её operation_id.

        :param operation_id: Идентификатор операции.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(f"/api/v1/operations/{operation_id}")

    def get_operation_receipt_api(self, operation_id: str) -> Response:
        """
        Получить чек по операции.

        :param operation_id: Идентификатор операции.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get(f"/api/v1/operations/operation-receipt/{operation_id}")

    def get_operations_api(self, query: GetOperationsQueryDict) -> Response:
        """
        Получить список операций для счёта.

        :param query: Словарь с параметрами запроса, например: {'accountId': '123'}.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get("/api/v1/operations", params=QueryParams(**query))

    def get_operations_summary_api(self, query: GetOperationsSummaryQueryDict) -> Response:
        """
        Получить статистику по операциям для счёта.

        :param query: Словарь с параметрами запроса, например: {'accountId': '123'}.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.get("/api/v1/operations/operations-summary", params=QueryParams(**query))

    def make_fee_operation_api(self, request: MakeFeeOperationRequestDict) -> Response:
        """
        Создать операцию комиссии.

        :param request: Словарь с status, amount, cardId и accountId.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/operations/make-fee-operation", json=request)

    def make_top_up_operation_api(self, request: MakeTopUpOperationRequestDict) -> Response:
        """
        Создать операцию пополнения.

        :param request: Словарь с status, amount, cardId и accountId.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/operations/make-top-up-operation", json=request)

    def make_cashback_operation_api(self, request: MakeCashbackOperationRequestDict) -> Response:
        """
        Создать операцию кэшбэка.

        :param request: Словарь с status, amount, cardId и accountId.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/operations/make-cashback-operation", json=request)

    def make_transfer_operation_api(self, request: MakeTransferOperationRequestDict) -> Response:
        """
        Создать операцию перевода.

        :param request: Словарь с status, amount, cardId и accountId.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/operations/make-transfer-operation", json=request)

    def make_purchase_operation_api(self, request: MakePurchaseOperationRequestDict) -> Response:
        """
        Создать операцию покупки.

        :param request: Словарь с status, amount, cardId, accountId и category.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/operations/make-purchase-operation", json=request)

    def make_bill_payment_operation_api(self, request: MakeBillPaymentOperationRequestDict) -> Response:
        """
        Создать операцию оплаты по счёту.

        :param request: Словарь с status, amount, cardId и accountId.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/operations/make-bill-payment-operation", json=request)

    def make_cash_withdrawal_operation_api(
        self, request: MakeCashWithdrawalOperationRequestDict
    ) -> Response:
        """
        Создать операцию снятия наличных.

        :param request: Словарь с status, amount, cardId и accountId.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/operations/make-cash-withdrawal-operation", json=request)

    def get_operation(self, operation_id: str) -> GetOperationResponseDict:
        """
        Получить операцию и вернуть разобранный JSON.

        :param operation_id: Идентификатор операции.
        :return: Словарь с ключом operation.
        """
        response = self.get_operation_api(operation_id)
        return response.json()

    def get_operation_receipt(self, operation_id: str) -> GetOperationReceiptResponseDict:
        """
        Получить чек по операции и вернуть разобранный JSON.

        :param operation_id: Идентификатор операции.
        :return: Словарь с ключом receipt.
        """
        response = self.get_operation_receipt_api(operation_id)
        return response.json()

    def get_operations(self, account_id: str) -> GetOperationsResponseDict:
        """
        Получить список операций счёта и вернуть разобранный JSON.

        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом operations.
        """
        query = GetOperationsQueryDict(accountId=account_id)
        response = self.get_operations_api(query)
        return response.json()

    def get_operations_summary(self, account_id: str) -> GetOperationsSummaryResponseDict:
        """
        Получить статистику по операциям счёта и вернуть разобранный JSON.

        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом summary.
        """
        query = GetOperationsSummaryQueryDict(accountId=account_id)
        response = self.get_operations_summary_api(query)
        return response.json()

    def make_fee_operation(self, card_id: str, account_id: str) -> MakeFeeOperationResponseDict:
        """
        Создать операцию комиссии и вернуть разобранный JSON.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом operation.
        """
        request = MakeFeeOperationRequestDict(
            status="COMPLETED",
            amount=55.77,
            cardId=card_id,
            accountId=account_id,
        )
        response = self.make_fee_operation_api(request)
        return response.json()

    def make_top_up_operation(self, card_id: str, account_id: str) -> MakeTopUpOperationResponseDict:
        """
        Создать операцию пополнения и вернуть разобранный JSON.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом operation.
        """
        request = MakeTopUpOperationRequestDict(
            status="COMPLETED",
            amount=1500.11,
            cardId=card_id,
            accountId=account_id,
        )
        response = self.make_top_up_operation_api(request)
        return response.json()

    def make_cashback_operation(self, card_id: str, account_id: str) -> MakeCashbackOperationResponseDict:
        """
        Создать операцию кэшбэка и вернуть разобранный JSON.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом operation.
        """
        request = MakeCashbackOperationRequestDict(
            status="COMPLETED",
            amount=10.5,
            cardId=card_id,
            accountId=account_id,
        )
        response = self.make_cashback_operation_api(request)
        return response.json()

    def make_transfer_operation(self, card_id: str, account_id: str) -> MakeTransferOperationResponseDict:
        """
        Создать операцию перевода и вернуть разобранный JSON.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом operation.
        """
        request = MakeTransferOperationRequestDict(
            status="COMPLETED",
            amount=20.25,
            cardId=card_id,
            accountId=account_id,
        )
        response = self.make_transfer_operation_api(request)
        return response.json()

    def make_purchase_operation(
        self, card_id: str, account_id: str, category: str = "taxi"
    ) -> MakePurchaseOperationResponseDict:
        """
        Создать операцию покупки и вернуть разобранный JSON.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :param category: Категория покупки.
        :return: Словарь с ключом operation.
        """
        request = MakePurchaseOperationRequestDict(
            status="IN_PROGRESS",
            amount=77.99,
            cardId=card_id,
            accountId=account_id,
            category=category,
        )
        response = self.make_purchase_operation_api(request)
        return response.json()

    def make_bill_payment_operation(
        self, card_id: str, account_id: str
    ) -> MakeBillPaymentOperationResponseDict:
        """
        Создать операцию оплаты по счёту и вернуть разобранный JSON.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом operation.
        """
        request = MakeBillPaymentOperationRequestDict(
            status="COMPLETED",
            amount=30.0,
            cardId=card_id,
            accountId=account_id,
        )
        response = self.make_bill_payment_operation_api(request)
        return response.json()

    def make_cash_withdrawal_operation(
        self, card_id: str, account_id: str
    ) -> MakeCashWithdrawalOperationResponseDict:
        """
        Создать операцию снятия наличных и вернуть разобранный JSON.

        :param card_id: Идентификатор карты.
        :param account_id: Идентификатор счёта.
        :return: Словарь с ключом operation.
        """
        request = MakeCashWithdrawalOperationRequestDict(
            status="COMPLETED",
            amount=25.0,
            cardId=card_id,
            accountId=account_id,
        )
        response = self.make_cash_withdrawal_operation_api(request)
        return response.json()


def build_operations_gateway_http_client() -> OperationsGatewayHTTPClient:
    """
    Функция создаёт экземпляр OperationsGatewayHTTPClient с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию OperationsGatewayHTTPClient.
    """
    return OperationsGatewayHTTPClient(client=build_gateway_http_client())
