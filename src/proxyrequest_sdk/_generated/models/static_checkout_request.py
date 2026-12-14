from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.crypto_currency_enum import CryptoCurrencyEnum
from ..models.invoice_create_request_gateway_enum import InvoiceCreateRequestGatewayEnum
from ..models.invoice_create_request_status_enum import InvoiceCreateRequestStatusEnum
from ..models.password_mode_enum import PasswordModeEnum
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.isp_credential_request import IspCredentialRequest


T = TypeVar("T", bound="StaticCheckoutRequest")


@_attrs_define
class StaticCheckoutRequest:
    """Invoice transport validation with an explicitly composed application command."""

    gateway: InvoiceCreateRequestGatewayEnum
    """ * `revolut` - revolut * `paypal` - paypal * `coinbase` - coinbase * `cryptomus` - cryptomus * `stripe` -
    stripe * `coingate` - coingate * `wallet` - wallet * `manual` - manual * `whitepay` - whitepay * `wayforpay` -
    wayforpay * `usegateway` - usegateway * `binance` - binance * `anymoney` - anymoney * `coinpayments` -
    coinpayments * `checkoutcom` - checkoutcom * `nowpayments` - nowpayments * `btcpay` - btcpay * `braintree` -
    braintree * `monobank` - monobank * `liqpay` - liqpay * `iyzico` - iyzico * `paytr` - paytr * `payu` - payu *
    `tpay` - tpay * `przelewy24` - przelewy24 * `gopay` - gopay * `comgate` - comgate * `monei` - monei * `redsys` -
    redsys * `payplug` - payplug * `mollie` - mollie * `unzer` - unzer * `payone` - payone * `nexi_xpay` - nexi_xpay
    * `halyk_epay` - halyk_epay * `kaspi_pay` - kaspi_pay * `vipps_mobilepay` - vipps_mobilepay * `paytrail` -
    paytrail * `crypto` - crypto * `credit_card` - credit_card """
    country_code: str | Unset = UNSET
    company_vat_number: str | Unset = UNSET
    company_name: str | Unset = UNSET
    company_registration_number: str | Unset = UNSET
    crypto_currency: CryptoCurrencyEnum | Unset = UNSET
    """ * `btc` - btc * `eth` - eth * `usdt` - usdt """
    payment_currency: str | Unset = UNSET
    coupon_code: str | Unset = UNSET
    expected_total: int | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    credentials: list[IspCredentialRequest] | Unset = _attrs_field(
        default=UNSET, kw_only=True, repr=False
    )
    """ Administrator API key only, for paid manual ISP checkout with independent credentials. Supply one unique
    username per IP in reservation orders/line order. Passwords must match password_mode. Both fields are 24
    lowercase hex characters. """
    status: InvoiceCreateRequestStatusEnum | Unset = UNSET
    """ * `pending` - pending * `paid` - paid """
    password_mode: PasswordModeEnum | Unset = UNSET
    """ * `unique` - unique * `shared` - shared """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.isp_credential_request import IspCredentialRequest

        gateway = self.gateway.value

        country_code = self.country_code

        company_vat_number = self.company_vat_number

        company_name = self.company_name

        company_registration_number = self.company_registration_number

        crypto_currency: str | Unset = UNSET
        if not isinstance(self.crypto_currency, Unset):
            crypto_currency = self.crypto_currency.value

        payment_currency = self.payment_currency

        coupon_code = self.coupon_code

        expected_total = self.expected_total

        idempotency_key = self.idempotency_key

        credentials: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.credentials, Unset):
            credentials = []
            for credentials_item_data in self.credentials:
                credentials_item = credentials_item_data.to_dict()
                credentials.append(credentials_item)

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        password_mode: str | Unset = UNSET
        if not isinstance(self.password_mode, Unset):
            password_mode = self.password_mode.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gateway": gateway,
            }
        )
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if company_vat_number is not UNSET:
            field_dict["company_vat_number"] = company_vat_number
        if company_name is not UNSET:
            field_dict["company_name"] = company_name
        if company_registration_number is not UNSET:
            field_dict["company_registration_number"] = company_registration_number
        if crypto_currency is not UNSET:
            field_dict["crypto_currency"] = crypto_currency
        if payment_currency is not UNSET:
            field_dict["payment_currency"] = payment_currency
        if coupon_code is not UNSET:
            field_dict["coupon_code"] = coupon_code
        if expected_total is not UNSET:
            field_dict["expected_total"] = expected_total
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if credentials is not UNSET:
            field_dict["credentials"] = credentials
        if status is not UNSET:
            field_dict["status"] = status
        if password_mode is not UNSET:
            field_dict["password_mode"] = password_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.isp_credential_request import IspCredentialRequest

        d = dict(src_dict)
        gateway = InvoiceCreateRequestGatewayEnum(d.pop("gateway"))

        country_code = d.pop("country_code", UNSET)

        company_vat_number = d.pop("company_vat_number", UNSET)

        company_name = d.pop("company_name", UNSET)

        company_registration_number = d.pop("company_registration_number", UNSET)

        _crypto_currency = d.pop("crypto_currency", UNSET)
        crypto_currency: CryptoCurrencyEnum | Unset
        if isinstance(_crypto_currency, Unset):
            crypto_currency = UNSET
        else:
            crypto_currency = CryptoCurrencyEnum(_crypto_currency)

        payment_currency = d.pop("payment_currency", UNSET)

        coupon_code = d.pop("coupon_code", UNSET)

        expected_total = d.pop("expected_total", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        _credentials = d.pop("credentials", UNSET)
        credentials: list[IspCredentialRequest] | Unset = UNSET
        if _credentials is not UNSET:
            credentials = []
            for credentials_item_data in _credentials:
                credentials_item = IspCredentialRequest.from_dict(credentials_item_data)

                credentials.append(credentials_item)

        _status = d.pop("status", UNSET)
        status: InvoiceCreateRequestStatusEnum | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = InvoiceCreateRequestStatusEnum(_status)

        _password_mode = d.pop("password_mode", UNSET)
        password_mode: PasswordModeEnum | Unset
        if isinstance(_password_mode, Unset):
            password_mode = UNSET
        else:
            password_mode = PasswordModeEnum(_password_mode)

        static_checkout_request = cls(
            gateway=gateway,
            country_code=country_code,
            company_vat_number=company_vat_number,
            company_name=company_name,
            company_registration_number=company_registration_number,
            crypto_currency=crypto_currency,
            payment_currency=payment_currency,
            coupon_code=coupon_code,
            expected_total=expected_total,
            idempotency_key=idempotency_key,
            credentials=credentials,
            status=status,
            password_mode=password_mode,
        )

        static_checkout_request.additional_properties = d
        return static_checkout_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
