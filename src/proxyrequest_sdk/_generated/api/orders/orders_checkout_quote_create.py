from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...._response import parse_response

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.checkout_quote import CheckoutQuote
from ...models.orders_checkout_quote_create_response_400 import OrdersCheckoutQuoteCreateResponse400
from ...models.orders_checkout_quote_create_response_401 import OrdersCheckoutQuoteCreateResponse401
from ...models.orders_checkout_quote_create_response_403 import OrdersCheckoutQuoteCreateResponse403
from ...models.orders_checkout_quote_create_response_404 import OrdersCheckoutQuoteCreateResponse404
from ...models.static_checkout_quote_request import StaticCheckoutQuoteRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: StaticCheckoutQuoteRequest,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(accept_language, Unset):
        headers["Accept-Language"] = accept_language

    if not isinstance(x_impersonate_user, Unset):
        headers["X-Impersonate-User"] = x_impersonate_user

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/{id}/checkout/quote".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()
    _kwargs["json"].pop("credentials", None)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    CheckoutQuote
    | OrdersCheckoutQuoteCreateResponse400
    | OrdersCheckoutQuoteCreateResponse401
    | OrdersCheckoutQuoteCreateResponse403
    | OrdersCheckoutQuoteCreateResponse404
    | None
):
    if response.status_code == 200:
        response_200 = CheckoutQuote.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = OrdersCheckoutQuoteCreateResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = OrdersCheckoutQuoteCreateResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = OrdersCheckoutQuoteCreateResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = OrdersCheckoutQuoteCreateResponse404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    CheckoutQuote
    | OrdersCheckoutQuoteCreateResponse400
    | OrdersCheckoutQuoteCreateResponse401
    | OrdersCheckoutQuoteCreateResponse403
    | OrdersCheckoutQuoteCreateResponse404
]:
    parsed = parse_response(_parse_response, client=client, response=response)
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=parsed,
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: StaticCheckoutQuoteRequest,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> Response[
    CheckoutQuote
    | OrdersCheckoutQuoteCreateResponse400
    | OrdersCheckoutQuoteCreateResponse401
    | OrdersCheckoutQuoteCreateResponse403
    | OrdersCheckoutQuoteCreateResponse404
]:
    """Quote order checkout

     Preview the billing price and the external IP groups fixed in this reservation.

    Args:
        id (UUID):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (StaticCheckoutQuoteRequest): Invoice transport validation with an explicitly
            composed application command.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckoutQuote | OrdersCheckoutQuoteCreateResponse400 | OrdersCheckoutQuoteCreateResponse401 | OrdersCheckoutQuoteCreateResponse403 | OrdersCheckoutQuoteCreateResponse404]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        accept_language=accept_language,
        x_impersonate_user=x_impersonate_user,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: StaticCheckoutQuoteRequest,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> (
    CheckoutQuote
    | OrdersCheckoutQuoteCreateResponse400
    | OrdersCheckoutQuoteCreateResponse401
    | OrdersCheckoutQuoteCreateResponse403
    | OrdersCheckoutQuoteCreateResponse404
    | None
):
    """Quote order checkout

     Preview the billing price and the external IP groups fixed in this reservation.

    Args:
        id (UUID):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (StaticCheckoutQuoteRequest): Invoice transport validation with an explicitly
            composed application command.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckoutQuote | OrdersCheckoutQuoteCreateResponse400 | OrdersCheckoutQuoteCreateResponse401 | OrdersCheckoutQuoteCreateResponse403 | OrdersCheckoutQuoteCreateResponse404
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        accept_language=accept_language,
        x_impersonate_user=x_impersonate_user,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: StaticCheckoutQuoteRequest,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> Response[
    CheckoutQuote
    | OrdersCheckoutQuoteCreateResponse400
    | OrdersCheckoutQuoteCreateResponse401
    | OrdersCheckoutQuoteCreateResponse403
    | OrdersCheckoutQuoteCreateResponse404
]:
    """Quote order checkout

     Preview the billing price and the external IP groups fixed in this reservation.

    Args:
        id (UUID):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (StaticCheckoutQuoteRequest): Invoice transport validation with an explicitly
            composed application command.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckoutQuote | OrdersCheckoutQuoteCreateResponse400 | OrdersCheckoutQuoteCreateResponse401 | OrdersCheckoutQuoteCreateResponse403 | OrdersCheckoutQuoteCreateResponse404]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        accept_language=accept_language,
        x_impersonate_user=x_impersonate_user,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: StaticCheckoutQuoteRequest,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> (
    CheckoutQuote
    | OrdersCheckoutQuoteCreateResponse400
    | OrdersCheckoutQuoteCreateResponse401
    | OrdersCheckoutQuoteCreateResponse403
    | OrdersCheckoutQuoteCreateResponse404
    | None
):
    """Quote order checkout

     Preview the billing price and the external IP groups fixed in this reservation.

    Args:
        id (UUID):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (StaticCheckoutQuoteRequest): Invoice transport validation with an explicitly
            composed application command.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckoutQuote | OrdersCheckoutQuoteCreateResponse400 | OrdersCheckoutQuoteCreateResponse401 | OrdersCheckoutQuoteCreateResponse403 | OrdersCheckoutQuoteCreateResponse404
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            accept_language=accept_language,
            x_impersonate_user=x_impersonate_user,
        )
    ).parsed
