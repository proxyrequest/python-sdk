from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID

if TYPE_CHECKING:
    from ..models.cart_line_request import CartLineRequest


T = TypeVar("T", bound="IspCartGroupRequest")


@_attrs_define
class IspCartGroupRequest:
    term_id: UUID
    items: list[CartLineRequest]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.cart_line_request import CartLineRequest

        term_id = str(self.term_id)

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "term_id": term_id,
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cart_line_request import CartLineRequest

        d = dict(src_dict)
        term_id = UUID(d.pop("term_id"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = CartLineRequest.from_dict(items_item_data)

            items.append(items_item)

        isp_cart_group_request = cls(
            term_id=term_id,
            items=items,
        )

        isp_cart_group_request.additional_properties = d
        return isp_cart_group_request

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
