from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.isp_cart_group_request import IspCartGroupRequest


T = TypeVar("T", bound="IspCartPurchaseRequest")


@_attrs_define
class IspCartPurchaseRequest:
    groups: list[IspCartGroupRequest]
    idempotency_key: str
    independent_credentials: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.isp_cart_group_request import IspCartGroupRequest

        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)

        idempotency_key = self.idempotency_key

        independent_credentials = self.independent_credentials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "groups": groups,
                "idempotency_key": idempotency_key,
            }
        )
        if independent_credentials is not UNSET:
            field_dict["independent_credentials"] = independent_credentials

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.isp_cart_group_request import IspCartGroupRequest

        d = dict(src_dict)
        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = IspCartGroupRequest.from_dict(groups_item_data)

            groups.append(groups_item)

        idempotency_key = d.pop("idempotency_key")

        independent_credentials = d.pop("independent_credentials", UNSET)

        isp_cart_purchase_request = cls(
            groups=groups,
            idempotency_key=idempotency_key,
            independent_credentials=independent_credentials,
        )

        isp_cart_purchase_request.additional_properties = d
        return isp_cart_purchase_request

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
