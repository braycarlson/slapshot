from __future__ import annotations

from typing_extensions import Any

from slapshot.endpoints import WebEndpoint
from slapshot.enums import GameType, Team
from slapshot.models import Roster
from slapshot.request import Request, request_build
from slapshot.resource import AsyncResource, SyncResource
from slapshot.validation import season_validate


def club_stats(team: Team | str, season: int | None, game_type: GameType | int) -> Request:
    assert len(team) > 0
    assert isinstance(season, int | None)
    assert isinstance(game_type, int)

    if season is None:
        url = WebEndpoint.CLUB_STATS_NOW.format(team=team)
        return request_build(url)

    season_validate(season)
    url = WebEndpoint.CLUB_STATS.format(team=team, season=season, game_type=game_type)
    return request_build(url)


def club_stats_seasons(team: Team | str) -> Request:
    assert len(team) > 0

    url = WebEndpoint.CLUB_STATS_SEASONS.format(team=team)
    return request_build(url)


def prospects(team: Team | str) -> Request:
    assert len(team) > 0

    url = WebEndpoint.PROSPECTS.format(team=team)
    return request_build(url)


def roster(team: Team | str, season: int | None) -> Request:
    assert len(team) > 0
    assert isinstance(season, int | None)

    if season is None:
        url = WebEndpoint.ROSTER_CURRENT.format(team=team)
        return request_build(url)

    season_validate(season)
    url = WebEndpoint.ROSTER.format(team=team, season=season)
    return request_build(url)


def roster_seasons(team: Team | str) -> Request:
    assert len(team) > 0

    url = WebEndpoint.ROSTER_SEASONS.format(team=team)
    return request_build(url)


class Teams(SyncResource):
    """A class for the team endpoints of the web API."""

    def club_stats(
        self,
        team: Team | str,
        *,
        season: int | None = None,
        game_type: GameType | int = GameType.REGULAR,
    ) -> Any:
        """
        A method that returns the statistics of the players on a team.

        :param team: The team or its abbreviation.
        :param season: The season, such as 20252026, or None for the current season.
        :param game_type: The type of game. It is ignored if the season is None.
        :return: The decoded JSON.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert len(team) > 0
        assert isinstance(season, int | None)
        assert isinstance(game_type, int)

        request = club_stats(team, season, game_type)
        return self._get(request)

    def club_stats_seasons(self, team: Team | str) -> Any:
        """
        A method that returns the seasons that have statistics for a team.

        :param team: The team or its abbreviation.
        :return: The decoded JSON.
        """

        assert len(team) > 0

        request = club_stats_seasons(team)
        return self._get(request)

    def prospects(self, team: Team | str) -> Any:
        """
        A method that returns the prospects of a team.

        :param team: The team or its abbreviation.
        :return: The decoded JSON.
        """

        assert len(team) > 0

        request = prospects(team)
        return self._get(request)

    def roster(self, team: Team | str, *, season: int | None = None) -> Roster:
        """
        A method that returns the roster of a team.

        :param team: The team or its abbreviation.
        :param season: The season, such as 20252026, or None for the current season.
        :return: The roster of the team.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert len(team) > 0
        assert isinstance(season, int | None)

        request = roster(team, season)
        return self._get_model(request, Roster)

    def roster_seasons(self, team: Team | str) -> Any:
        """
        A method that returns the seasons that have a roster for a team.

        :param team: The team or its abbreviation.
        :return: The decoded JSON.
        """

        assert len(team) > 0

        request = roster_seasons(team)
        return self._get(request)


class AsyncTeams(AsyncResource):
    """A class for the asynchronous team endpoints of the web API."""

    async def club_stats(
        self,
        team: Team | str,
        *,
        season: int | None = None,
        game_type: GameType | int = GameType.REGULAR,
    ) -> Any:
        """
        A method that returns the statistics of the players on a team.

        :param team: The team or its abbreviation.
        :param season: The season, such as 20252026, or None for the current season.
        :param game_type: The type of game. It is ignored if the season is None.
        :return: The decoded JSON.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert len(team) > 0
        assert isinstance(season, int | None)
        assert isinstance(game_type, int)

        request = club_stats(team, season, game_type)
        return await self._get(request)

    async def club_stats_seasons(self, team: Team | str) -> Any:
        """
        A method that returns the seasons that have statistics for a team.

        :param team: The team or its abbreviation.
        :return: The decoded JSON.
        """

        assert len(team) > 0

        request = club_stats_seasons(team)
        return await self._get(request)

    async def prospects(self, team: Team | str) -> Any:
        """
        A method that returns the prospects of a team.

        :param team: The team or its abbreviation.
        :return: The decoded JSON.
        """

        assert len(team) > 0

        request = prospects(team)
        return await self._get(request)

    async def roster(self, team: Team | str, *, season: int | None = None) -> Roster:
        """
        A method that returns the roster of a team.

        :param team: The team or its abbreviation.
        :param season: The season, such as 20252026, or None for the current season.
        :return: The roster of the team.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert len(team) > 0
        assert isinstance(season, int | None)

        request = roster(team, season)
        return await self._get_model(request, Roster)

    async def roster_seasons(self, team: Team | str) -> Any:
        """
        A method that returns the seasons that have a roster for a team.

        :param team: The team or its abbreviation.
        :return: The decoded JSON.
        """

        assert len(team) > 0

        request = roster_seasons(team)
        return await self._get(request)
