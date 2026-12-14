from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...._response import parse_response

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.orders_proxy_password_reset_create_response_400 import (
    OrdersProxyPasswordResetCreateResponse400,
)
from ...models.orders_proxy_password_reset_create_response_401 import (
    OrdersProxyPasswordResetCreateResponse401,
)
from ...models.orders_proxy_password_reset_create_response_403 import (
    OrdersProxyPasswordResetCreateResponse403,
)
from ...models.orders_proxy_password_reset_create_response_404 import (
    OrdersProxyPasswordResetCreateResponse404,
)
from ...models.proxy_password_reset_response import ProxyPasswordResetResponse
from ...models.static_password_reset_request import StaticPasswordResetRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID


def _get_kwargs(
    id: UUID,
    *,
    body: StaticPasswordResetRequest | Unset = UNSET,
    endpoint_id: UUID | Unset = UNSET,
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

    params: dict[str, Any] = {}

    json_endpoint_id: str | Unset = UNSET
    if not isinstance(endpoint_id, Unset):
        json_endpoint_id = str(endpoint_id)
    params["endpoint_id"] = json_endpoint_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/{id}/proxy-password/reset".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    OrdersProxyPasswordResetCreateResponse400
    | OrdersProxyPasswordResetCreateResponse401
    | OrdersProxyPasswordResetCreateResponse403
    | OrdersProxyPasswordResetCreateResponse404
    | ProxyPasswordResetResponse
    | None
):
    if response.status_code == 200:
        response_200 = ProxyPasswordResetResponse.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = ProxyPasswordResetResponse.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = OrdersProxyPasswordResetCreateResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = OrdersProxyPasswordResetCreateResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = OrdersProxyPasswordResetCreateResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = OrdersProxyPasswordResetCreateResponse404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    OrdersProxyPasswordResetCreateResponse400
    | OrdersProxyPasswordResetCreateResponse401
    | OrdersProxyPasswordResetCreateResponse403
    | OrdersProxyPasswordResetCreateResponse404
    | ProxyPasswordResetResponse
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
    body: StaticPasswordResetRequest | Unset = UNSET,
    endpoint_id: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> Response[
    OrdersProxyPasswordResetCreateResponse400
    | OrdersProxyPasswordResetCreateResponse401
    | OrdersProxyPasswordResetCreateResponse403
    | OrdersProxyPasswordResetCreateResponse404
    | ProxyPasswordResetResponse
]:
    """Rotate the password for a static rental order

     Rotate all supported credentials in the order, or select the shared credential group of one
    endpoint. An active superuser API key may supply a generated 24-character lowercase hexadecimal
    password for one eligible, independently provisioned ProxyVenture endpoint with an Idempotency-Key
    header. Supplier resets return 202. Poll the endpoint password_rotation_status and read the new
    credentials after success.

    Args:
        id (UUID):
        endpoint_id (UUID | Unset):
        idempotency_key (str | Unset):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (StaticPasswordResetRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrdersProxyPasswordResetCreateResponse400 | OrdersProxyPasswordResetCreateResponse401 | OrdersProxyPasswordResetCreateResponse403 | OrdersProxyPasswordResetCreateResponse404 | ProxyPasswordResetResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        endpoint_id=endpoint_id,
        idempotency_key=idempotency_key,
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
    body: StaticPasswordResetRequest | Unset = UNSET,
    endpoint_id: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> (
    OrdersProxyPasswordResetCreateResponse400
    | OrdersProxyPasswordResetCreateResponse401
    | OrdersProxyPasswordResetCreateResponse403
    | OrdersProxyPasswordResetCreateResponse404
    | ProxyPasswordResetResponse
    | None
):
    """Rotate the password for a static rental order

     Rotate all supported credentials in the order, or select the shared credential group of one
    endpoint. An active superuser API key may supply a generated 24-character lowercase hexadecimal
    password for one eligible, independently provisioned ProxyVenture endpoint with an Idempotency-Key
    header. Supplier resets return 202. Poll the endpoint password_rotation_status and read the new
    credentials after success.

    Args:
        id (UUID):
        endpoint_id (UUID | Unset):
        idempotency_key (str | Unset):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (StaticPasswordResetRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrdersProxyPasswordResetCreateResponse400 | OrdersProxyPasswordResetCreateResponse401 | OrdersProxyPasswordResetCreateResponse403 | OrdersProxyPasswordResetCreateResponse404 | ProxyPasswordResetResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        endpoint_id=endpoint_id,
        idempotency_key=idempotency_key,
        accept_language=accept_language,
        x_impersonate_user=x_impersonate_user,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: StaticPasswordResetRequest | Unset = UNSET,
    endpoint_id: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> Response[
    OrdersProxyPasswordResetCreateResponse400
    | OrdersProxyPasswordResetCreateResponse401
    | OrdersProxyPasswordResetCreateResponse403
    | OrdersProxyPasswordResetCreateResponse404
    | ProxyPasswordResetResponse
]:
    """Rotate the password for a static rental order

     Rotate all supported credentials in the order, or select the shared credential group of one
    endpoint. An active superuser API key may supply a generated 24-character lowercase hexadecimal
    password for one eligible, independently provisioned ProxyVenture endpoint with an Idempotency-Key
    header. Supplier resets return 202. Poll the endpoint password_rotation_status and read the new
    credentials after success.

    Args:
        id (UUID):
        endpoint_id (UUID | Unset):
        idempotency_key (str | Unset):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (StaticPasswordResetRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrdersProxyPasswordResetCreateResponse400 | OrdersProxyPasswordResetCreateResponse401 | OrdersProxyPasswordResetCreateResponse403 | OrdersProxyPasswordResetCreateResponse404 | ProxyPasswordResetResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        endpoint_id=endpoint_id,
        idempotency_key=idempotency_key,
        accept_language=accept_language,
        x_impersonate_user=x_impersonate_user,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: StaticPasswordResetRequest | Unset = UNSET,
    endpoint_id: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    accept_language: str | Unset = UNSET,
    x_impersonate_user: str | Unset = UNSET,
) -> (
    OrdersProxyPasswordResetCreateResponse400
    | OrdersProxyPasswordResetCreateResponse401
    | OrdersProxyPasswordResetCreateResponse403
    | OrdersProxyPasswordResetCreateResponse404
    | ProxyPasswordResetResponse
    | None
):
    """Rotate the password for a static rental order

     Rotate all supported credentials in the order, or select the shared credential group of one
    endpoint. An active superuser API key may supply a generated 24-character lowercase hexadecimal
    password for one eligible, independently provisioned ProxyVenture endpoint with an Idempotency-Key
    header. Supplier resets return 202. Poll the endpoint password_rotation_status and read the new
    credentials after success.

    Args:
        id (UUID):
        endpoint_id (UUID | Unset):
        idempotency_key (str | Unset):
        accept_language (str | Unset):  Defaults to the client language.
        x_impersonate_user (str | Unset):
        body (StaticPasswordResetRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrdersProxyPasswordResetCreateResponse400 | OrdersProxyPasswordResetCreateResponse401 | OrdersProxyPasswordResetCreateResponse403 | OrdersProxyPasswordResetCreateResponse404 | ProxyPasswordResetResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            endpoint_id=endpoint_id,
            idempotency_key=idempotency_key,
            accept_language=accept_language,
            x_impersonate_user=x_impersonate_user,
        )
    ).parsed
