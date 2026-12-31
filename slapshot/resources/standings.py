from __future__ import annotations

from typing_extensions import Any

from slapshot.endpoints import WebEndpoint
from slapshot.models import StandingsResponse
from slapshot.request import Request, request_build
from slapshot.resource import AsyncResource, SyncResource
from slapshot.validation import date_validate


def standings_by_date(date: str) -> Request:
    assert isinstance(date, str)

    date_validate(date)

    url = WebEndpoint.STANDINGS_BY_DATE.format(date=date)
    return request_build(url)


def standings_now() -> Request:
    return request_build(WebEndpoint.STANDINGS_NOW)


def standings_seasons() -> Request:
    return request_build(WebEndpoint.STANDINGS_SEASONS)


class Standings(SyncResource):
    """A class for the standings endpoints of the web API."""

    def by_date(self, date: str) -> StandingsResponse:
        """
        A method that returns the standings on a date.

        :param date: The date in the format YYYY-MM-DD.
        :return: The standings.
        :raises InvalidDateError: If the date does not have this format.
        """

        assert isinstance(date, str)

        request = standings_by_date(date)
        return self._get_model(request, StandingsResponse)

    def now(self) -> StandingsResponse:
        """A method that returns the current standings."""

        request = standings_now()
        return self._get_model(request, StandingsResponse)

    def seasons(self) -> Any:
        """A method that returns the seasons that have standings."""

        request = standings_seasons()
        return self._get(request)


class AsyncStandings(AsyncResource):
    """A class for the asynchronous standings endpoints of the web API."""

    async def by_date(self, date: str) -> StandingsResponse:
        """
        A method that returns the standings on a date.

        :param date: The date in the format YYYY-MM-DD.
        :return: The standings.
        :raises InvalidDateError: If the date does not have this format.
        """

        assert isinstance(date, str)

        request = standings_by_date(date)
        return await self._get_model(request, StandingsResponse)

    async def now(self) -> StandingsResponse:
        """A method that returns the current standings."""

        request = standings_now()
        return await self._get_model(request, StandingsResponse)

    async def seasons(self) -> Any:
        """A method that returns the seasons that have standings."""

        request = standings_seasons()
        return await self._get(request)
