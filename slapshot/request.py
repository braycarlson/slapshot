from __future__ import annotations

import json

from typing_extensions import Any, NamedTuple, Sequence

from slapshot.exceptions import InvalidCayenneValueError


class Request(NamedTuple):
    """A class for the URL and the query parameters of a request."""

    url: str
    params: dict[str, Any]


def request_build(url: str, params: dict[str, Any] | None = None) -> Request:
    """
    A function that creates a request.

    :param url: The URL of the request.
    :param params: The query parameters. Parameters with a value of None are removed.
    :return: The request.
    """

    assert len(url) > 0
    assert isinstance(params, dict | None)

    if params is None:
        return Request(url, {})

    filtered = {key: value for key, value in params.items() if value is not None}

    return Request(url, filtered)


def cayenne_build_value(value: Any) -> str:
    """
    A function that formats a value for a cayenne expression.

    :param value: The value to format.
    :return: The formatted value.
    :raises InvalidCayenneValueError: If the value is a string that contains a double
        quote.
    """

    assert value is not None

    if isinstance(value, bool):
        return 'true' if value else 'false'

    if isinstance(value, str):
        if '"' in value:
            raise InvalidCayenneValueError(value)

        return f'"{value}"'

    return str(value)


def cayenne_build(conditions: dict[str, Any]) -> str | None:
    """
    A function that creates a cayenne expression.

    :param conditions: The names and values of the fields. Fields with a value of None
        are removed.
    :return: The expression, or None if there are no conditions.
    """

    assert isinstance(conditions, dict)

    clauses = [
        f'{key}={cayenne_build_value(value)}'
        for key, value in conditions.items()
        if value is not None
    ]

    if not clauses:
        return None

    return ' and '.join(clauses)


def sort_build(sort: str | Sequence[dict[str, str]] | None) -> str | None:
    """
    A function that creates the sort parameter of a stats report.

    :param sort: The name of a property, or a sequence of dictionaries with a property
        and a direction.
    :return: The sort parameter, or None if there is no sort.
    """

    assert not isinstance(sort, dict)

    if sort is None:
        return None

    if isinstance(sort, str):
        return sort

    return json.dumps(list(sort))
