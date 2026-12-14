# Static ISP and datacenter rentals

Use the static rental API to read assigned endpoints, buy more addresses, or
extend selected endpoints. This guide assumes static rentals are enabled on the
API deployment and the integration can retrieve proxy credentials. Keep
credentials and exported URLs in your secret store.

## Connect to a previously purchased proxy

```python
import os
from uuid import UUID

from proxyrequest_sdk import UNSET, Client
from proxyrequest_sdk.models import StaticExportRetrieveProtocol

with Client.with_api_key(os.environ["PROXYREQUEST_API_KEY"]) as client:
    order_id = UUID(os.environ["PROXYREQUEST_STATIC_ORDER_ID"])
    rental = client.orders.get_rental(order_id, limit=100)
    for endpoint in rental.results:
        if endpoint.ready and endpoint.id is not UNSET:
            # Persist the endpoint ID so you can update the connection after a replacement.
            endpoint_reference = UUID(endpoint.id)
    urls = client.static_proxies.export_urls(
        order_id=order_id,
        protocol=StaticExportRetrieveProtocol.HTTP,
    ).splitlines()
    # Supply these URLs to the proxy configuration of your workload.
```

Check `rental.next_` and advance `offset` to read more endpoint pages. For
structured connections, use the active entries in each ready endpoint's
`connections`. Use its individual username and password when supplied. A
shared-credential order exposes `rental.username` and `rental.proxy_password`.
The export includes only endpoints usable with the selected protocol. Read the
rental again after an IP replacement to pick up the new connection for the same
endpoint ID.

## Reserve, pay, and renew

Choose the offer from `client.orders.list_catalog()`. This example uses a wallet
with sufficient balance. Store the mutation keys with the corresponding
business operation before sending the request and reuse them after a timeout.

```python
import os
from uuid import UUID

from proxyrequest_sdk import UNSET, Client
from proxyrequest_sdk.models import (
    InvoiceCreateRequestGatewayEnum,
    PurchaseMutationRequest,
    RenewalCheckoutRequest,
    RenewalRequestRequest,
    RenewalSelectionRequest,
    StaticCheckoutRequest,
)

wallet = InvoiceCreateRequestGatewayEnum.WALLET
with Client.with_api_key(os.environ["PROXYREQUEST_API_KEY"]) as client:
    offer_id = UUID(os.environ["PROXYREQUEST_STATIC_OFFER_ID"])
    operation = os.environ["YOUR_PURCHASE_OPERATION_ID"]
    reservation = client.orders.reserve(
        body=PurchaseMutationRequest(offer_id=offer_id),
        idempotency_key=f"{operation}-reserve",
    )
    order_id = reservation.id
    quote = client.orders.quote_checkout(order_id, body=StaticCheckoutRequest(gateway=wallet))
    invoice = client.orders.checkout(
        order_id,
        body=StaticCheckoutRequest(gateway=wallet, expected_total=quote.total),
        idempotency_key=f"{operation}-checkout",
    )

    # Poll this read with backoff until fulfillment is settled or your wait expires.
    # Payment status alone cannot confirm that an individual endpoint is usable.
    rental = client.orders.get_rental(order_id)
    ready = [
        UUID(endpoint.id)
        for endpoint in rental.results
        if endpoint.ready and endpoint.renewable and endpoint.id is not UNSET
    ]
    if ready:
        term = rental.snapshot.term_id
        billing = RenewalCheckoutRequest(gateway=wallet)
        preview = client.orders.quote_renewal(
            order_id,
            body=RenewalSelectionRequest(term_id=term, invoice=billing, endpoint_ids=ready),
        )
        # Call renew when your application is ready to pay for the next period.
        renewal = client.orders.renew(
            order_id,
            body=RenewalRequestRequest(
                term_id=term, invoice=billing, endpoint_ids=ready, expected_total=preview.total,
            ),
            idempotency_key=os.environ["YOUR_RENEWAL_OPERATION_ID"],
        )
```

Checkout may return `provisioning`. Poll the rental independently of the
invoice, with a bounded deadline. A partial delivery can contain ready
endpoints and failed or refunded items. Inspect the matching invoice entry
in `rental.invoices` for its result and refund amount. If an operation fails
with `ApiError.code == "price_changed"`, fetch a new quote before authorizing
a different total. An idempotency conflict requires checking the original
operation before sending another payment.

The same methods are available on `AsyncClient`. For example,
`await client.orders.get_rental(order_id)` returns the same `RentalDetail`.

## Check out an ISP cart

Use `IspCartPurchaseRequest` to send the cart grouped by rental term, with
each item containing a location and quantity. Set `independent_credentials`
to `True` to reserve one independent login per IP. Use
`reservation.orders` to read reserved countries, quantities and unit prices
when the deployment returns this field. Quote and check out the entire cart with `reservation.order_id`.

To choose a password mode for an independent reservation, set
`StaticCheckoutRequest.password_mode` to `PasswordModeEnum.UNIQUE` or
`PasswordModeEnum.SHARED`. Reuse the confirmed mode when retrying the same
checkout.

To record a payment already collected by your service, an administrator
can use the `MANUAL` gateway and `InvoiceCreateRequestStatusEnum.PAID` on
the checkout request, along with the quoted total and a stable idempotency
key. For renewal, pass the gateway and status in the nested
`RenewalCheckoutRequest` and the quoted total in `RenewalRequestRequest`.
When present, `extended_until` in the quote is the earliest projected expiry
and `extended_until_latest` is the latest if the selected IPs have different
projected expiry dates.

### Supply credentials at paid checkout

Use a server-side administrator API key. Reserve the cart with
`independent_credentials=True` and verify the quote before collecting payment.
An unavailable or missing capability means this deployment or reservation
cannot accept supplied credentials. Keep the same request body and key in
secure storage for retries. Avoid logging the request body.

```python
from secrets import token_hex

from proxyrequest_sdk import UNSET
from proxyrequest_sdk.models import (
    InvoiceCreateRequestGatewayEnum,
    InvoiceCreateRequestStatusEnum,
    IspCredentialRequest,
    PasswordModeEnum,
    StaticCheckoutQuoteRequest,
    StaticCheckoutRequest,
)

manual = InvoiceCreateRequestGatewayEnum.MANUAL
quote = client.orders.quote_checkout(
    reservation.order_id, body=StaticCheckoutQuoteRequest(gateway=manual)
)
if quote.supports_explicit_credentials is not True or reservation.orders is UNSET:
    raise RuntimeError("This reservation cannot use supplied credentials")

pairs = [
    IspCredentialRequest(username=token_hex(12), password=token_hex(12))
    for order in reservation.orders
    for item in order.items
    for _ in range(item.quantity)
]
payment = StaticCheckoutRequest(
    gateway=manual,
    status=InvoiceCreateRequestStatusEnum.PAID,
    expected_total=quote.total,
    password_mode=PasswordModeEnum.UNIQUE,
    credentials=pairs,
)
# Persist the pairs and checkout_key, then collect the quoted amount externally.
invoice = client.orders.checkout(
    reservation.order_id, body=payment, idempotency_key=checkout_key
)
```

Supply one pair per IP in the order returned by the reservation. Each value
must be 24 lowercase hexadecimal characters. Usernames must be unique.
For `PasswordModeEnum.SHARED`, generate the password once and use it for every
pair. Omit `credentials` for automatic generation. Existing calls that pass
`StaticCheckoutRequest` to `quote_checkout` still work and omit credentials.

## Rotate proxy credentials

Use `client.orders.reset_proxy_password(order_id)` for an order-wide reset.
To rotate the credentials shared by one endpoint group, pass its endpoint ID.
Check the selected endpoint's `capabilities["rotate_password"]` before submitting.

```python
rotation = client.orders.reset_proxy_password_with_response(
    order_id, endpoint_id=endpoint_id, idempotency_key=rotation_key
)
if rotation.status_code == 202:
    # Read this endpoint with bounded backoff until the rotation settles.
    endpoint = client.static_proxies.get_endpoint(endpoint_id)
```

Reuse the same key if you retry a rotation. A 200 response completes the
rotation immediately. After a 202, check
`password_rotation_status` on the selected endpoint before refreshing the
credentials for every member of its group. An unsupported provider returns
`ApiError.code == "unsupported_operation"`.

An administrator can supply a new password for a supported independent
endpoint. Check its `set_password` capability first. Supply a fresh 24-character
lowercase hexadecimal password and keep the endpoint ID, password and key
unchanged on retries. The username stays the same.

```python
from proxyrequest_sdk.models import StaticPasswordResetRequest

rotation = client.orders.reset_proxy_password_with_response(
    order_id,
    endpoint_id=endpoint_id,
    idempotency_key=rotation_key,
    body=StaticPasswordResetRequest(password=new_password),
)
```
