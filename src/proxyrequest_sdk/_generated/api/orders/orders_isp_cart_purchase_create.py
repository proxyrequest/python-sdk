from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...._response import parse_response

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.isp_cart_purchase_request import IspCartPurchaseRequest
from ...models.isp_cart_reservation import IspCartReservation
from ...models.orders_isp_cart_purchase_create_response_400 import (
    OrdersIspCartPurchaseCreateResponse400,
)
from ...models.orders_isp_cart_purchase_create_response_401 import (
    OrdersIspCartPurchaseCreateResponse401,
)
from ...models.orders_isp_cart_purchase_create_response_403 import (
    OrdersIspCartPurchaseCreateResponse403,
)
from ...models.static_mutation_error import StaticMutationError
from ...types import UNSET, Unset
from typing import cast


def _get_kwargs(
    *,
    body: IspCartPurchaseRequest,
    idempotency_key: str | Unset = UNSET,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(accept_language, Unset):
        headers["Accept-Language"] = accept_language

    if not isinstance(x_impersonate_user, Unset):
        headers["X-Impersonate-User"] = x_impersonate_user

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/isp-cart/purchase",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    IspCartReservation
    | OrdersIspCartPurchaseCreateResponse400
    | OrdersIspCartPurchaseCreateResponse401
    | OrdersIspCartPurchaseCreateResponse403
    | StaticMutationError
    | None
):
    if response.status_code == 201:
        response_201 = IspCartReservation.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = OrdersIspCartPurchaseCreateResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = OrdersIspCartPurchaseCreateResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = OrdersIspCartPurchaseCreateResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = StaticMutationError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    IspCartReservation
    | OrdersIspCartPurchaseCreateResponse400
    | OrdersIspCartPurchaseCreateResponse401
    | OrdersIspCartPurchaseCreateResponse403
    | StaticMutationError
]:
    parsed = parse_response(_parse_response, client=client, response=response)
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=parsed,
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: IspCartPurchaseRequest,
    idempotency_key: str | Unset = UNSET,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> Response[
    IspCartReservation
    | OrdersIspCartPurchaseCreateResponse400
    | OrdersIspCartPurchaseCreateResponse401
    | OrdersIspCartPurchaseCreateResponse403
    | StaticMutationError
]:
    """Reserve an ISP cart

     Reserve every rental term in one transaction. Use the top-level order ID to check out or cancel the
    complete cart. The orders list contains the anchor and its members with the locations and unit
    prices recorded at reservation.

    Args:
        idempotency_key (str | Unset):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (IspCartPurchaseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IspCartReservation | OrdersIspCartPurchaseCreateResponse400 | OrdersIspCartPurchaseCreateResponse401 | OrdersIspCartPurchaseCreateResponse403 | StaticMutationError]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        accept_language=accept_language,
        x_impersonate_user=x_impersonate_user,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: IspCartPurchaseRequest,
    idempotency_key: str | Unset = UNSET,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> (
    IspCartReservation
    | OrdersIspCartPurchaseCreateResponse400
    | OrdersIspCartPurchaseCreateResponse401
    | OrdersIspCartPurchaseCreateResponse403
    | StaticMutationError
    | None
):
    """Reserve an ISP cart

     Reserve every rental term in one transaction. Use the top-level order ID to check out or cancel the
    complete cart. The orders list contains the anchor and its members with the locations and unit
    prices recorded at reservation.

    Args:
        idempotency_key (str | Unset):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (IspCartPurchaseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IspCartReservation | OrdersIspCartPurchaseCreateResponse400 | OrdersIspCartPurchaseCreateResponse401 | OrdersIspCartPurchaseCreateResponse403 | StaticMutationError
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        accept_language=accept_language,
        x_impersonate_user=x_impersonate_user,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: IspCartPurchaseRequest,
    idempotency_key: str | Unset = UNSET,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> Response[
    IspCartReservation
    | OrdersIspCartPurchaseCreateResponse400
    | OrdersIspCartPurchaseCreateResponse401
    | OrdersIspCartPurchaseCreateResponse403
    | StaticMutationError
]:
    """Reserve an ISP cart

     Reserve every rental term in one transaction. Use the top-level order ID to check out or cancel the
    complete cart. The orders list contains the anchor and its members with the locations and unit
    prices recorded at reservation.

    Args:
        idempotency_key (str | Unset):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (IspCartPurchaseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IspCartReservation | OrdersIspCartPurchaseCreateResponse400 | OrdersIspCartPurchaseCreateResponse401 | OrdersIspCartPurchaseCreateResponse403 | StaticMutationError]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        accept_language=accept_language,
        x_impersonate_user=x_impersonate_user,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: IspCartPurchaseRequest,
    idempotency_key: str | Unset = UNSET,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> (
    IspCartReservation
    | OrdersIspCartPurchaseCreateResponse400
    | OrdersIspCartPurchaseCreateResponse401
    | OrdersIspCartPurchaseCreateResponse403
    | StaticMutationError
    | None
):
    """Reserve an ISP cart

     Reserve every rental term in one transaction. Use the top-level order ID to check out or cancel the
    complete cart. The orders list contains the anchor and its members with the locations and unit
    prices recorded at reservation.

    Args:
        idempotency_key (str | Unset):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (IspCartPurchaseRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IspCartReservation | OrdersIspCartPurchaseCreateResponse400 | OrdersIspCartPurchaseCreateResponse401 | OrdersIspCartPurchaseCreateResponse403 | StaticMutationError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            accept_language=accept_language,
            x_impersonate_user=x_impersonate_user,
        )
    ).parsed
