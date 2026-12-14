from __future__ import annotations

import json
from uuid import UUID

import httpx
import pytest
from test_backend_compatibility import FIXTURES, mocked_client, result

from proxyrequest_sdk import UNSET, ApiError
from proxyrequest_sdk.models import (
    CartLineRequest,
    InvoiceCreateRequestGatewayEnum,
    InvoiceCreateRequestStatusEnum,
    IspCartGroupRequest,
    IspCartPurchaseRequest,
    IspCartReservation,
    IspCredentialRequest,
    LocationSelectionRequest,
    PasswordModeEnum,
    PurchaseMutationRequest,
    RenewalCheckoutRequest,
    RenewalRequestRequest,
    RenewalSelectionRequest,
    StaticCheckoutQuoteRequest,
    StaticCheckoutRequest,
    StaticExportRetrieveProtocol,
    StaticPasswordResetRequest,
)

ORDER = UUID("550e8400-e29b-41d4-a716-446655440001")
TERM = UUID("550e8400-e29b-41d4-a716-446655440002")
OFFER = UUID("550e8400-e29b-41d4-a716-446655440003")
ENDPOINT = UUID("550e8400-e29b-41d4-a716-446655440004")
INVOICE = UUID("550e8400-e29b-41d4-a716-446655440005")
WALLET = InvoiceCreateRequestGatewayEnum.WALLET
MANUAL = InvoiceCreateRequestGatewayEnum.MANUAL
PAID = InvoiceCreateRequestStatusEnum.PAID
DATE = "2026-11-26T11:00:00Z"
SNAPSHOT = {
    "version": 2,
    "term_id": str(TERM),
    "duration_kind": "hours",
    "duration_value": 24,
    "quantity": 1,
    "price_cents": 150,
    "currency": "USD",
    "country_code": "US",
    "allocation_mode": "dedicated",
    "network_class": "isp",
    "hold_hours": 24,
    "commission_rate": "0",
    "commission_type": "percentage",
}


@pytest.mark.asyncio
@pytest.mark.parametrize("asynchronous", [False, True])
async def test_isp_cart_reserves_multiple_terms_with_one_key(asynchronous: bool) -> None:
    key = "isp-cart-reservation"
    reservation = {"order_id": str(ORDER), "reserved_until": DATE}
    body = IspCartPurchaseRequest(
        groups=[
            IspCartGroupRequest(
                term_id=TERM,
                items=[
                    CartLineRequest(
                        quantity=1, location=LocationSelectionRequest(country_code="US")
                    )
                ],
            ),
            IspCartGroupRequest(
                term_id=OFFER,
                items=[
                    CartLineRequest(
                        quantity=2, location=LocationSelectionRequest(country_code="GB")
                    )
                ],
            ),
        ],
        idempotency_key=key,
    )
    responses: list[httpx.Response | httpx.HTTPError] = [
        httpx.ReadError("Response lost after reservation"),
        httpx.Response(201, json=reservation, headers={"Idempotency-Replayed": "true"}),
        httpx.Response(409, json={"code": "idempotency_conflict", "detail": "Conflict"}),
    ]
    async with mocked_client(asynchronous, responses) as (client, requests):
        response = await result(client.orders.reserve_isp_cart_with_response(body=body))
        assert response.status_code == 201
        assert response.idempotency_replayed
        assert isinstance(response.data, IspCartReservation)
        assert response.data.order_id == ORDER
        assert response.data.reserved_until.isoformat() == "2026-11-26T11:00:00+00:00"
        assert response.data.orders is UNSET
        assert response.data.independent_credentials is UNSET

        different_cart = IspCartPurchaseRequest(groups=body.groups[:1], idempotency_key=key)
        with pytest.raises(ApiError) as captured:
            await result(client.orders.reserve_isp_cart(body=different_cart, idempotency_key=key))

        assert captured.value.status_code == 409
        assert captured.value.code == "idempotency_conflict"
        assert captured.value.idempotency_key == key
        assert [request.method for request in requests] == ["POST"] * 3
        assert all(request.url.path == "/api/v1/orders/isp-cart/purchase" for request in requests)
        assert all(request.headers["Idempotency-Key"] == key for request in requests)
        assert requests[0].content == requests[1].content
        assert json.loads(requests[2].content) == different_cart.to_dict()
        assert json.loads(requests[0].content) == {
            "groups": [
                {
                    "term_id": str(TERM),
                    "items": [{"quantity": 1, "location": {"country_code": "US"}}],
                },
                {
                    "term_id": str(OFFER),
                    "items": [{"quantity": 2, "location": {"country_code": "GB"}}],
                },
            ],
            "idempotency_key": key,
        }


@pytest.mark.asyncio
@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("password_mode", [PasswordModeEnum.UNIQUE, PasswordModeEnum.SHARED])
async def test_isp_reservation_and_paid_checkout_with_selected_password_mode(
    asynchronous: bool,
    password_mode: PasswordModeEnum,
) -> None:
    independent = password_mode is PasswordModeEnum.UNIQUE
    reservation = {
        "order_id": str(ORDER),
        "reserved_until": DATE,
        "independent_credentials": independent,
        "orders": [
            {
                "order_id": str(ORDER),
                "term_id": str(TERM),
                "quantity": 2,
                "items": [
                    {
                        "quantity": 2,
                        "location": {"country_code": "us"},
                        "unit_price_cents": 150,
                    }
                ],
            }
        ],
    }
    responses = [
        httpx.Response(201, json=reservation),
        httpx.Response(201, json=FIXTURES["invoice_full"]),
    ]
    body = IspCartPurchaseRequest(
        groups=[
            IspCartGroupRequest(
                term_id=TERM,
                items=[
                    CartLineRequest(
                        quantity=2, location=LocationSelectionRequest(country_code="us")
                    )
                ],
            ),
        ],
        idempotency_key="reserve-cart",
        independent_credentials=independent,
    )
    async with mocked_client(asynchronous, responses) as (client, requests):
        reserved = await result(client.orders.reserve_isp_cart(body=body))
        assert reserved.order_id == ORDER
        assert reserved.independent_credentials is independent
        order = reserved.orders[0]
        assert (order.order_id, order.term_id, order.quantity) == (ORDER, TERM, 2)
        assert order.items[0].location.country_code == "us"
        assert order.items[0].unit_price_cents == 150

        await result(
            client.orders.checkout(
                reserved.order_id,
                body=StaticCheckoutRequest(
                    gateway=MANUAL,
                    status=PAID,
                    password_mode=password_mode,
                    expected_total=300,
                ),
                idempotency_key="checkout-cart",
            )
        )
        assert json.loads(requests[0].content)["independent_credentials"] is independent
        assert requests[1].url.path == f"/api/v1/orders/{ORDER}/checkout"
        assert requests[1].headers["Idempotency-Key"] == "checkout-cart"
        assert json.loads(requests[1].content) == {
            "gateway": "manual",
            "status": "paid",
            "password_mode": password_mode.value,
            "expected_total": 300,
        }


@pytest.mark.asyncio
@pytest.mark.parametrize("asynchronous", [False, True])
async def test_static_rental_purchase_carries_one_header_across_lost_response(
    asynchronous: bool,
) -> None:
    purchase = {
        "id": str(ORDER),
        "order_id": str(ORDER),
        "status": "reserved",
        "snapshot": SNAPSHOT,
        "reserved_until": DATE,
        "invoice_id": None,
    }
    invoice = {**FIXTURES["invoice_full"], "id": str(INVOICE), "rental_status": "provisioning"}
    responses: list[httpx.Response | httpx.HTTPError] = [
        httpx.ReadError("Response lost after reservation"),
        httpx.Response(201, json=purchase),
        httpx.Response(200, json={"total": 150, "currency": "USD", "groups": []}),
        httpx.Response(201, json=invoice),
        httpx.Response(200, json=invoice),
        httpx.Response(
            409, json={"code": "idempotency_conflict", "non_field_errors": ["Conflict"]}
        ),
    ]
    async with mocked_client(asynchronous, responses) as (client, requests):
        reserved = await result(
            client.orders.reserve(
                body=PurchaseMutationRequest(offer_id=OFFER, idempotency_key="reserve")
            )
        )
        assert reserved.order_id == ORDER
        assert reserved.snapshot.term_id == TERM
        quote = await result(
            client.orders.quote_checkout(ORDER, body=StaticCheckoutRequest(gateway=WALLET))
        )
        assert quote.supports_explicit_credentials is UNSET
        checkout = StaticCheckoutRequest(gateway=WALLET, expected_total=quote.total)
        first = await result(
            client.orders.checkout_with_response(ORDER, body=checkout, idempotency_key="pay")
        )
        replay = await result(
            client.orders.checkout_with_response(ORDER, body=checkout, idempotency_key="pay")
        )
        assert (first.status_code, replay.status_code, first.data.id) == (201, 200, replay.data.id)
        with pytest.raises(ApiError) as captured:
            await result(client.orders.checkout(ORDER, body=checkout, idempotency_key="pay"))
        assert captured.value.code == "idempotency_conflict"
        assert captured.value.idempotency_key == "pay"
        assert [req.headers["Idempotency-Key"] for req in requests[:2]] == ["reserve", "reserve"]
        assert requests[0].content == requests[1].content
        assert "Idempotency-Key" not in requests[2].headers
        assert json.loads(requests[3].content)["expected_total"] == 150


@pytest.mark.asyncio
@pytest.mark.parametrize("asynchronous", [False, True])
async def test_static_rental_read_export_and_renew(asynchronous: bool) -> None:
    rental = {
        "count": 1,
        "next": None,
        "previous": None,
        "results": [
            {
                "id": str(ENDPOINT),
                "order_id": str(ORDER),
                "allowed_ips": [],
                "periods": [],
                "connections": [
                    {
                        "address_id": str(ENDPOINT),
                        "assignment_id": str(ENDPOINT),
                        "source_ip": "192.0.2.20",
                        "host": "192.0.2.20",
                        "country_code": "us",
                        "http_port": 8080,
                        "socks_port": 1080,
                        "state": "active",
                        "asn": None,
                        "username": "synthetic-user",
                        "password": "synthetic-password",
                    }
                ],
                "max_bandwidth_mbps": None,
                "capabilities": {"suspend": True},
                "group_id": None,
                "group_size": 1,
                "renewable": True,
                "ready": True,
            }
        ],
        "groups": [],
        "order_id": str(ORDER),
        "user_id": str(ORDER),
        "package_id": str(OFFER),
        "package_name": "ISP",
        "status": "fulfilled",
        "renewable_count": 1,
        "snapshot": SNAPSHOT,
        "invoice_id": str(INVOICE),
        "reserved_until": None,
        "terms": [],
        "invoices": [],
        "independent_credentials": True,
        "credential_mode": "per_endpoint",
        "capabilities": {"suspend": True},
    }
    lines = "socks5://synthetic-user:synthetic-password@192.0.2.20:1080\n"
    responses = [
        httpx.Response(200, json=rental),
        httpx.Response(200, text=lines, headers={"Content-Type": "text/plain; charset=utf-8"}),
        httpx.Response(200, text="", headers={"Content-Type": "text/plain; charset=utf-8"}),
        httpx.Response(
            200,
            json={
                "total": 50,
                "currency": "USD",
                "endpoint_ids": [str(ENDPOINT)],
                "quantity": 1,
                "extended_until": "2026-12-15T12:30:00Z",
                "extended_until_latest": "2026-12-16T12:30:00Z",
            },
        ),
        httpx.Response(201, json=FIXTURES["invoice_full"]),
    ]
    async with mocked_client(asynchronous, responses) as (client, requests):
        order = await result(client.orders.get_rental(ORDER, limit=1))
        assert order.independent_credentials is True
        assert order.results[0].ready
        assert order.results[0].connections[0].country_code == "us"
        assert order.results[0].connections[0].socks_port == 1080
        exported = await result(
            client.static_proxies.export_urls_with_response(
                order_id=ORDER,
                protocol=StaticExportRetrieveProtocol.SOCKS5,
            )
        )
        assert exported.data == lines
        assert await result(client.static_proxies.export_urls(order_id=ORDER)) == ""
        billing = RenewalCheckoutRequest(gateway=MANUAL, status=PAID)
        quote = await result(
            client.orders.quote_renewal(
                ORDER,
                body=RenewalSelectionRequest(
                    term_id=TERM, invoice=billing, endpoint_ids=[ENDPOINT]
                ),
            )
        )
        assert quote.extended_until.isoformat() == "2026-12-15T12:30:00+00:00"
        assert quote.extended_until_latest.isoformat() == "2026-12-16T12:30:00+00:00"
        renewal = RenewalRequestRequest(
            term_id=TERM,
            invoice=billing,
            endpoint_ids=quote.endpoint_ids,
            expected_total=quote.total,
        )
        await result(client.orders.renew(ORDER, body=renewal, idempotency_key="renew"))
        assert requests[0].url.params["limit"] == "1"
        assert requests[1].url.params["order_id"] == str(ORDER)
        assert requests[1].url.params["protocol"] == "socks5"
        assert requests[4].headers["Idempotency-Key"] == "renew"
        renewal_body = json.loads(requests[4].content)
        assert renewal_body["endpoint_ids"] == [str(ENDPOINT)]
        assert renewal_body["invoice"] == {"gateway": "manual", "status": "paid"}
        assert renewal_body["expected_total"] == 50


@pytest.mark.asyncio
@pytest.mark.parametrize("asynchronous", [False, True])
async def test_password_rotation_preserves_order_reset_and_can_target_a_group(
    asynchronous: bool,
) -> None:
    responses: list[httpx.Response | httpx.HTTPError] = [
        httpx.Response(200, json={"message": "Password reset successfully.", "success": True}),
        httpx.ReadError("Response lost after queued rotation"),
        httpx.Response(202, json={"message": "Password rotation queued.", "success": True}),
        httpx.Response(
            200,
            json={
                "id": str(ENDPOINT),
                "order_id": str(ORDER),
                "allowed_ips": [],
                "periods": [],
                "connections": [],
                "max_bandwidth_mbps": None,
                "capabilities": {"rotate_password": True},
                "password_rotation_status": "succeeded",
            },
        ),
        httpx.Response(400, json={"code": "unsupported_operation", "detail": "Unavailable."}),
    ]
    async with mocked_client(asynchronous, responses) as (client, requests):
        immediate = await result(client.orders.reset_proxy_password(ORDER))
        assert immediate.success
        queued = await result(
            client.orders.reset_proxy_password_with_response(
                ORDER, endpoint_id=ENDPOINT, idempotency_key="rotate-endpoint"
            )
        )
        assert queued.status_code == 202 and queued.data.success
        endpoint = await result(client.static_proxies.get_endpoint(ENDPOINT))
        assert endpoint.password_rotation_status == "succeeded"
        with pytest.raises(ApiError) as captured:
            await result(client.orders.reset_proxy_password(ORDER, endpoint_id=ENDPOINT))
        assert captured.value.code == "unsupported_operation"
        assert [r.method for r in requests] == ["POST", "POST", "POST", "GET", "POST"]
        assert all(not r.content for r in requests)
        assert "endpoint_id" not in requests[0].url.params
        assert "Idempotency-Key" not in requests[0].headers
        for request in requests[1:3]:
            assert request.url.params["endpoint_id"] == str(ENDPOINT)
            assert request.headers["Idempotency-Key"] == "rotate-endpoint"


@pytest.mark.asyncio
@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("mode", [PasswordModeEnum.UNIQUE, PasswordModeEnum.SHARED])
async def test_explicit_credentials_only_sent_at_checkout(
    asynchronous: bool, mode: PasswordModeEnum
) -> None:
    quote = {"total": 300, "currency": "USD", "groups": []}
    responses: list[httpx.Response | httpx.HTTPError] = [
        httpx.Response(200, json={**quote, "supports_explicit_credentials": False}),
        httpx.Response(200, json={**quote, "supports_explicit_credentials": True}),
        httpx.ReadError("Response lost after checkout"),
        httpx.Response(200, json=FIXTURES["invoice_full"]),
    ]
    pairs = [
        IspCredentialRequest(username="a" * 24, password="c" * 24),
        IspCredentialRequest(
            username="b" * 24, password=("c" if mode is PasswordModeEnum.SHARED else "d") * 24
        ),
    ]
    payment = StaticCheckoutRequest(
        gateway=MANUAL, status=PAID, expected_total=300, credentials=pairs, password_mode=mode
    )
    assert pairs[0].password not in repr(payment)
    assert pairs[0].username not in repr(payment)
    async with mocked_client(asynchronous, responses) as (client, requests):
        unsupported = await result(
            client.orders.quote_checkout(ORDER, body=StaticCheckoutQuoteRequest(gateway=MANUAL))
        )
        assert unsupported.supports_explicit_credentials is False
        supported = await result(client.orders.quote_checkout_with_response(ORDER, body=payment))
        assert supported.data.supports_explicit_credentials is True
        assert all("credentials" not in json.loads(request.content) for request in requests)
        await result(client.orders.checkout(ORDER, body=payment, idempotency_key="manual-isp"))
        assert requests[2].content == requests[3].content
        assert all(request.headers["Idempotency-Key"] == "manual-isp" for request in requests[2:])
        assert json.loads(requests[2].content) == {
            "gateway": "manual",
            "status": "paid",
            "expected_total": 300,
            "password_mode": mode.value,
            "credentials": [pair.to_dict() for pair in pairs],
        }


@pytest.mark.asyncio
@pytest.mark.parametrize("asynchronous", [False, True])
async def test_set_password_for_one_endpoint(asynchronous: bool) -> None:
    body = StaticPasswordResetRequest(password="0123456789abcdef01234567")
    assert str(body.password) not in repr(body)
    responses = [
        httpx.Response(202, json={"message": "Password rotation queued.", "success": True})
    ]
    async with mocked_client(asynchronous, responses) as (client, requests):
        queued = await result(
            client.orders.reset_proxy_password_with_response(
                ORDER, endpoint_id=ENDPOINT, idempotency_key="set-password", body=body
            )
        )
        assert queued.status_code == 202 and queued.data.success
        (request,) = requests
        assert request.url.path == f"/api/v1/orders/{ORDER}/proxy-password/reset"
        assert request.url.params["endpoint_id"] == str(ENDPOINT)
        assert request.headers["Idempotency-Key"] == "set-password"
        assert json.loads(request.content) == {"password": body.password}


def test_legacy_checkout_positional_arguments_still_select_payment_status_and_mode() -> None:
    request = StaticCheckoutRequest(
        MANUAL,
        UNSET,
        UNSET,
        UNSET,
        UNSET,
        UNSET,
        UNSET,
        UNSET,
        300,
        "pay",
        PAID,
        PasswordModeEnum.SHARED,
    )
    assert request.credentials is UNSET
    assert request.status is PAID
    assert request.password_mode is PasswordModeEnum.SHARED
