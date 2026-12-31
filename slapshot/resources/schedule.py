from __future__ import annotations

from typing_extensions import Any, TYPE_CHECKING

from slapshot.endpoints import WebEndpoint
from slapshot.request import Request, request_build
from slapshot.resource import AsyncResource, SyncResource
from slapshot.validation import date_validate, month_validate, season_validate

if TYPE_CHECKING:
    from slapshot.enums import Team


def schedule_by_date(date: str) -> Request:
    assert isinstance(date, str)

    date_validate(date)

    url = WebEndpoint.SCHEDULE_BY_DATE.format(date=date)
    return request_build(url)


def schedule_club_month(team: Team | str, month: str | None) -> Request:
    assert len(team) > 0
    assert isinstance(month, str | None)

    if month is None:
        url = WebEndpoint.SCHEDULE_CLUB_MONTH_NOW.format(team=team)
        return request_build(url)

    month_validate(month)

    url = WebEndpoint.SCHEDULE_CLUB_MONTH.format(team=team, month=month)
    return request_build(url)


def schedule_club_season(team: Team | str, season: int) -> Request:
    assert len(team) > 0
    assert isinstance(season, int)

    season_validate(season)

    url = WebEndpoint.SCHEDULE_CLUB_SEASON.format(team=team, season=season)
    return request_build(url)


def schedule_club_week(team: Team | str, date: str | None) -> Request:
    assert len(team) > 0
    assert isinstance(date, str | None)

    if date is None:
        url = WebEndpoint.SCHEDULE_CLUB_WEEK_NOW.format(team=team)
        return request_build(url)

    date_validate(date)

    url = WebEndpoint.SCHEDULE_CLUB_WEEK.format(team=team, date=date)
    return request_build(url)


def schedule_now() -> Request:
    return request_build(WebEndpoint.SCHEDULE_NOW)


class Schedule(SyncResource):
    """A class for the schedule endpoints of the web API."""

    def by_date(self, date: str) -> Any:
        """
        A method that returns the schedule of the league for the week that begins on a
        date.

        :param date: The date in the format YYYY-MM-DD.
        :return: The decoded JSON.
        :raises InvalidDateError: If the date does not have this format.
        """

        assert isinstance(date, str)

        request = schedule_by_date(date)
        return self._get(request)

    def club_month(self, team: Team | str, *, month: str | None = None) -> Any:
        """
        A method that returns the schedule of a team for a month.

        :param team: The team or its abbreviation.
        :param month: The month in the format YYYY-MM, or None for the current month.
        :return: The decoded JSON.
        :raises InvalidMonthError: If the month does not have this format.
        """

        assert len(team) > 0
        assert isinstance(month, str | None)

        request = schedule_club_month(team, month)
        return self._get(request)

    def club_season(self, team: Team | str, season: int) -> Any:
        """
        A method that returns the schedule of a team for a season.

        :param team: The team or its abbreviation.
        :param season: The season, such as 20252026.
        :return: The decoded JSON.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert len(team) > 0
        assert isinstance(season, int)

        request = schedule_club_season(team, season)
        return self._get(request)

    def club_week(self, team: Team | str, *, date: str | None = None) -> Any:
        """
        A method that returns the schedule of a team for the week that begins on a date.

        :param team: The team or its abbreviation.
        :param date: The date in the format YYYY-MM-DD, or None for the current week.
        :return: The decoded JSON.
        :raises InvalidDateError: If the date does not have this format.
        """

        assert len(team) > 0
        assert isinstance(date, str | None)

        request = schedule_club_week(team, date)
        return self._get(request)

    def now(self) -> Any:
        """A method that returns the schedule of the league for the current week."""

        request = schedule_now()
        return self._get(request)


class AsyncSchedule(AsyncResource):
    """A class for the asynchronous schedule endpoints of the web API."""

    async def by_date(self, date: str) -> Any:
        """
        A method that returns the schedule of the league for the week that begins on a
        date.

        :param date: The date in the format YYYY-MM-DD.
        :return: The decoded JSON.
        :raises InvalidDateError: If the date does not have this format.
        """

        assert isinstance(date, str)

        request = schedule_by_date(date)
        return await self._get(request)

    async def club_month(self, team: Team | str, *, month: str | None = None) -> Any:
        """
        A method that returns the schedule of a team for a month.

        :param team: The team or its abbreviation.
        :param month: The month in the format YYYY-MM, or None for the current month.
        :return: The decoded JSON.
        :raises InvalidMonthError: If the month does not have this format.
        """

        assert len(team) > 0
        assert isinstance(month, str | None)

        request = schedule_club_month(team, month)
        return await self._get(request)

    async def club_season(self, team: Team | str, season: int) -> Any:
        """
        A method that returns the schedule of a team for a season.

        :param team: The team or its abbreviation.
        :param season: The season, such as 20252026.
        :return: The decoded JSON.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert len(team) > 0
        assert isinstance(season, int)

        request = schedule_club_season(team, season)
        return await self._get(request)

    async def club_week(self, team: Team | str, *, date: str | None = None) -> Any:
        """
        A method that returns the schedule of a team for the week that begins on a date.

        :param team: The team or its abbreviation.
        :param date: The date in the format YYYY-MM-DD, or None for the current week.
        :return: The decoded JSON.
        :raises InvalidDateError: If the date does not have this format.
        """

        assert len(team) > 0
        assert isinstance(date, str | None)

        request = schedule_club_week(team, date)
        return await self._get(request)

    async def now(self) -> Any:
        """A method that returns the schedule of the league for the current week."""

        request = schedule_now()
        return await self._get(request)
