from __future__ import annotations

import pytest

from slapshot.introspect import unknown_fields
from slapshot.models import PlayerSearchResult, StandingsResponse


def test_known_fields_are_not_returned() -> None:
    payload = {'standings': [{'teamAbbrev': {'default': 'EDM'}, 'points': 100}]}
    assert unknown_fields(payload, StandingsResponse) == []


def test_unknown_fields_have_paths_in_document_order() -> None:
    payload = {
        'first': 1,
        'standings': [
            {'second': 1, 'teamAbbrev': {'third': 1}, 'teamName': {'fourth': 1}},
            {'fifth': 1, 'teamAbbrev': {'third': 1}},
        ],
    }

    assert unknown_fields(payload, StandingsResponse) == [
        'first',
        'standings[].second',
        'standings[].teamAbbrev.third',
        'standings[].teamName.fourth',
        'standings[].fifth',
    ]


def test_unknown_fields_of_list_model() -> None:
    payload = [{'playerId': '1', 'name': 'x', 'somethingBrandNew': 1}]
    assert unknown_fields(payload, list[PlayerSearchResult]) == ['[].somethingBrandNew']


def test_unknown_fields_rejects_bytes() -> None:
    with pytest.raises(AssertionError):
        unknown_fields(b'{}', StandingsResponse)


def test_unknown_fields_rejects_missing_model() -> None:
    with pytest.raises(AssertionError):
        unknown_fields({}, None)
