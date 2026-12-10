from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="RenewalQuote")


@_attrs_define
class RenewalQuote:
    total: int
    currency: str
    endpoint_ids: list[UUID]
    quantity: int
    extended_until: datetime.datetime | Unset = UNSET
    """ Earliest projected ISP rental expiry after renewal. """
    extended_until_latest: datetime.datetime | Unset = UNSET
    """ Latest projected ISP rental expiry, if it differs from the earliest. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total = self.total

        currency = self.currency

        endpoint_ids = []
        for endpoint_ids_item_data in self.endpoint_ids:
            endpoint_ids_item = str(endpoint_ids_item_data)
            endpoint_ids.append(endpoint_ids_item)

        quantity = self.quantity

        extended_until: str | Unset = UNSET
        if not isinstance(self.extended_until, Unset):
            extended_until = self.extended_until.isoformat()

        extended_until_latest: str | Unset = UNSET
        if not isinstance(self.extended_until_latest, Unset):
            extended_until_latest = self.extended_until_latest.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total": total,
                "currency": currency,
                "endpoint_ids": endpoint_ids,
                "quantity": quantity,
            }
        )
        if extended_until is not UNSET:
            field_dict["extended_until"] = extended_until
        if extended_until_latest is not UNSET:
            field_dict["extended_until_latest"] = extended_until_latest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total")

        currency = d.pop("currency")

        endpoint_ids = []
        _endpoint_ids = d.pop("endpoint_ids")
        for endpoint_ids_item_data in _endpoint_ids:
            endpoint_ids_item = UUID(endpoint_ids_item_data)

            endpoint_ids.append(endpoint_ids_item)

        quantity = d.pop("quantity")

        _extended_until = d.pop("extended_until", UNSET)
        extended_until: datetime.datetime | Unset
        if isinstance(_extended_until, Unset):
            extended_until = UNSET
        else:
            extended_until = datetime.datetime.fromisoformat(_extended_until)

        _extended_until_latest = d.pop("extended_until_latest", UNSET)
        extended_until_latest: datetime.datetime | Unset
        if isinstance(_extended_until_latest, Unset):
            extended_until_latest = UNSET
        else:
            extended_until_latest = datetime.datetime.fromisoformat(_extended_until_latest)

        renewal_quote = cls(
            total=total,
            currency=currency,
            endpoint_ids=endpoint_ids,
            quantity=quantity,
            extended_until=extended_until,
            extended_until_latest=extended_until_latest,
        )

        renewal_quote.additional_properties = d
        return renewal_quote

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
