from __future__ import annotations

import msgspec

from typing_extensions import Any


class UnknownFieldWarning(UserWarning):
    """A warning that is issued when a response contains a field that is not in its model."""


def unknown_fields(payload: Any, model: Any) -> list[str]:
    """
    A function that returns the fields of a response that are not in its model.

    Nested models and lists are included. The contents of a dictionary are not compared.

    :param payload: The decoded JSON of the response.
    :param model: The type of the model.
    :return: The paths of the fields, such as `standings[].teamName`.
    """

    assert not isinstance(payload, bytes)
    assert model is not None

    found: list[str] = []
    pending = [(payload, msgspec.inspect.type_info(model), '')]

    while pending:
        value, info, path = pending.pop()

        match info:
            case msgspec.inspect.StructType() if isinstance(value, dict):
                prefix = f'{path}.' if path else ''
                known = {field.encode_name: field.type for field in info.fields}

                found.extend(f'{prefix}{key}' for key in value if key not in known)

                children = [
                    (value[name], field_type, f'{prefix}{name}')
                    for name, field_type in known.items()
                    if name in value
                ]
            case msgspec.inspect.ListType() if isinstance(value, list):
                children = [(item, info.item_type, f'{path}[]') for item in value]
            case msgspec.inspect.UnionType():
                children = [
                    (value, member, path)
                    for member in info.types
                    if isinstance(member, (msgspec.inspect.StructType, msgspec.inspect.ListType))
                ]
            case _:
                children = []

        pending.extend(reversed(children))

    return list(dict.fromkeys(found))
