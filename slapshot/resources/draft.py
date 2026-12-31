from __future__ import annotations

from typing_extensions import Any

from slapshot.endpoints import WebEndpoint
from slapshot.request import Request, request_build
from slapshot.resource import AsyncResource, SyncResource
from slapshot.validation import draft_round_validate, identifier_validate


def draft_picks(year: int | None, draft_round: int | str) -> Request:
    assert isinstance(year, int | None)
    assert isinstance(draft_round, int | str)

    if year is None:
        return request_build(WebEndpoint.DRAFT_PICKS_NOW)

    identifier_validate(year, name='year')

    if isinstance(draft_round, int):
        draft_round_validate(draft_round)

    url = WebEndpoint.DRAFT_PICKS.format(year=year, round=draft_round)
    return request_build(url)


def draft_rankings(year: int | None, category: int) -> Request:
    assert isinstance(year, int | None)
    assert isinstance(category, int)

    if year is None:
        return request_build(WebEndpoint.DRAFT_RANKINGS_NOW)

    identifier_validate(year, name='year')

    url = WebEndpoint.DRAFT_RANKINGS.format(year=year, category=category)
    return request_build(url)


class Draft(SyncResource):
    """A class for the draft endpoints of the web API."""

    def picks(self, year: int | None = None, *, draft_round: int | str = 1) -> Any:
        """
        A method that returns the picks of a draft.

        :param year: The year of the draft, or None for the current draft.
        :param draft_round: The number of the round, or "all" for all rounds.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the year is not a positive integer.
        :raises InvalidDraftRoundError: If the round is less than 1.
        """

        assert isinstance(year, int | None)
        assert isinstance(draft_round, int | str)

        request = draft_picks(year, draft_round)
        return self._get(request)

    def rankings(self, year: int | None = None, *, category: int = 1) -> Any:
        """
        A method that returns the rankings of the prospects for a draft.

        :param year: The year of the draft, or None for the current draft.
        :param category: The category: North American skaters (1), international skaters
            (2), North American goalies (3) or international goalies (4).
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the year is not a positive integer.
        """

        assert isinstance(year, int | None)
        assert isinstance(category, int)

        request = draft_rankings(year, category)
        return self._get(request)


class AsyncDraft(AsyncResource):
    """A class for the asynchronous draft endpoints of the web API."""

    async def picks(self, year: int | None = None, *, draft_round: int | str = 1) -> Any:
        """
        A method that returns the picks of a draft.

        :param year: The year of the draft, or None for the current draft.
        :param draft_round: The number of the round, or "all" for all rounds.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the year is not a positive integer.
        :raises InvalidDraftRoundError: If the round is less than 1.
        """

        assert isinstance(year, int | None)
        assert isinstance(draft_round, int | str)

        request = draft_picks(year, draft_round)
        return await self._get(request)

    async def rankings(self, year: int | None = None, *, category: int = 1) -> Any:
        """
        A method that returns the rankings of the prospects for a draft.

        :param year: The year of the draft, or None for the current draft.
        :param category: The category: North American skaters (1), international skaters
            (2), North American goalies (3) or international goalies (4).
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the year is not a positive integer.
        """

        assert isinstance(year, int | None)
        assert isinstance(category, int)

        request = draft_rankings(year, category)
        return await self._get(request)
