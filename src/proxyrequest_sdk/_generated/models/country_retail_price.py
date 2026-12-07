from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="CountryRetailPrice")


@_attrs_define
class CountryRetailPrice:
    country_code: str
    purchase_price_cents: int
    renewal_price_cents: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        country_code = self.country_code

        purchase_price_cents = self.purchase_price_cents

        renewal_price_cents = self.renewal_price_cents

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "country_code": country_code,
                "purchase_price_cents": purchase_price_cents,
                "renewal_price_cents": renewal_price_cents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country_code = d.pop("country_code")

        purchase_price_cents = d.pop("purchase_price_cents")

        renewal_price_cents = d.pop("renewal_price_cents")

        country_retail_price = cls(
            country_code=country_code,
            purchase_price_cents=purchase_price_cents,
            renewal_price_cents=renewal_price_cents,
        )

        country_retail_price.additional_properties = d
        return country_retail_price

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
