from __future__ import annotations

from slapshot.endpoints import RecordsEndpoint
from slapshot.enums import GameType, Milestone, SortDirection
from slapshot.models import ResultSet
from slapshot.request import Request, cayenne_build, request_build
from slapshot.resource import AsyncResource, SyncResource
from slapshot.validation import identifier_validate, season_validate


def records_franchise_report(
    endpoint: RecordsEndpoint,
    franchise: int | None,
    team: int | None,
    season: int | None,
    sort: str | None,
    order: SortDirection | str | None,
) -> Request:
    assert isinstance(endpoint, RecordsEndpoint)
    assert isinstance(franchise, int | None)
    assert isinstance(team, int | None)
    assert isinstance(season, int | None)
    assert isinstance(sort, str | None)
    assert isinstance(order, str | None)

    if franchise is not None:
        identifier_validate(franchise, name='franchise')

    if team is not None:
        identifier_validate(team, name='team')

    if season is not None:
        season_validate(season)

    return request_build(
        endpoint,
        {
            'cayenneExp': cayenne_build(
                {'franchiseId': franchise, 'mostRecentTeamId': team, 'seasonId': season}
            ),
            'sort': sort,
            'dir': None if order is None else order.upper(),
        },
    )


def records_versus_franchise(
    endpoint: RecordsEndpoint, franchise: int | None, game_type: GameType | int | None
) -> Request:
    assert isinstance(endpoint, RecordsEndpoint)
    assert isinstance(franchise, int | None)
    assert isinstance(game_type, int | None)

    if franchise is not None:
        identifier_validate(franchise, name='franchise')

    return request_build(
        endpoint,
        {'cayenneExp': cayenne_build({'teamFranchiseId': franchise, 'gameTypeId': game_type})},
    )


def records_attendance() -> Request:
    return request_build(RecordsEndpoint.ATTENDANCE)


def records_draft(team: int | None, year: int | None) -> Request:
    assert isinstance(team, int | None)
    assert isinstance(year, int | None)

    if team is not None:
        identifier_validate(team, name='team')

    if year is not None:
        identifier_validate(year, name='year')

    return request_build(
        RecordsEndpoint.DRAFT,
        {'cayenneExp': cayenne_build({'draftedByTeamId': team, 'draftYear': year})},
    )


def records_milestone(name: Milestone) -> Request:
    assert isinstance(name, Milestone)

    url = RecordsEndpoint.MILESTONE.format(name=name)
    return request_build(url)


def records_officials(active: bool | None) -> Request:
    return request_build(
        RecordsEndpoint.OFFICIALS, {'cayenneExp': cayenne_build({'active': active})}
    )


def records_players(team: int | None) -> Request:
    assert isinstance(team, int | None)

    if team is None:
        return request_build(RecordsEndpoint.PLAYERS)

    identifier_validate(team, name='team')

    url = RecordsEndpoint.PLAYERS_BY_TEAM.format(team=team)
    return request_build(url)


def records_playoff_series(series: str | None, season: int | None) -> Request:
    assert isinstance(series, str | None)
    assert isinstance(season, int | None)

    if season is not None:
        season_validate(season)

    return request_build(
        RecordsEndpoint.PLAYOFF_SERIES,
        {'cayenneExp': cayenne_build({'seriesTitle': series, 'seasonId': season})},
    )


def records_trophies() -> Request:
    return request_build(RecordsEndpoint.TROPHIES)


class Records(SyncResource):
    """A class for the endpoints of the records API."""

    def all_time_record(
        self, franchise: int | None = None, game_type: GameType | int | None = None
    ) -> ResultSet:
        """
        A method that returns the record of a franchise against each opponent.

        :param franchise: The ID of the franchise, or None for all franchises.
        :param game_type: The type of game, or None for all types.
        :return: The rows of the report.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(game_type, int | None)

        request = records_versus_franchise(RecordsEndpoint.ALL_TIME_RECORD, franchise, game_type)
        return self._get_model(request, ResultSet)

    def attendance(self) -> ResultSet:
        """A method that returns the attendance of each season."""

        request = records_attendance()
        return self._get_model(request, ResultSet)

    def draft(self, *, team: int | None = None, year: int | None = None) -> ResultSet:
        """
        A method that returns the draft picks of a team or year.

        :param team: The ID of the team that drafted the players, or None for all teams.
        :param year: The year of the draft, or None for all years.
        :return: The rows of the report.
        :raises InvalidIdentifierError: If the ID or the year is not a positive integer.
        """

        assert isinstance(team, int | None)
        assert isinstance(year, int | None)

        request = records_draft(team, year)
        return self._get_model(request, ResultSet)

    def franchise_details(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the details of each franchise, such as the coaches and
        captains.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_DETAILS, franchise, team, season, sort, order
        )
        return self._get_model(request, ResultSet)

    def franchise_goalie_records(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the records of the goalies of each franchise.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_GOALIE_RECORDS, franchise, team, season, sort, order
        )
        return self._get_model(request, ResultSet)

    def franchise_season_records(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the records of each franchise for a single season.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_SEASON_RECORDS, franchise, team, season, sort, order
        )

        return self._get_model(request, ResultSet)

    def franchise_season_results(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the results of each franchise for each season.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_SEASON_RESULTS, franchise, team, season, sort, order
        )

        return self._get_model(request, ResultSet)

    def franchise_skater_records(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the records of the skaters of each franchise.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_SKATER_RECORDS, franchise, team, season, sort, order
        )

        return self._get_model(request, ResultSet)

    def franchise_team_totals(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the totals of each franchise for all seasons.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_TEAM_TOTALS, franchise, team, season, sort, order
        )

        return self._get_model(request, ResultSet)

    def franchises(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the franchises of the league.

        :param franchise: The ID of the franchise.
        :param team: The ID of the most recent team of the franchise.
        :param season: The season, such as 20252026.
        :param sort: The name of the property to sort by.
        :param order: The sort direction, such as ASC or DESC.
        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISES, franchise, team, season, sort, order
        )

        return self._get_model(request, ResultSet)

    def milestone(self, name: Milestone) -> ResultSet:
        """
        A method that returns the players who have reached a milestone.

        :param name: The milestone.
        :return: The rows of the report.
        """

        assert isinstance(name, Milestone)

        request = records_milestone(name)
        return self._get_model(request, ResultSet)

    def officials(self, active: bool | None = None) -> ResultSet:
        """
        A method that returns the officials of the league.

        :param active: True for active officials, False for inactive officials or None
            for all officials.
        :return: The rows of the report.
        """

        request = records_officials(active)
        return self._get_model(request, ResultSet)

    def players(self, team: int | None = None) -> ResultSet:
        """
        A method that returns the players of a team.

        :param team: The ID of the team, or None for all players.
        :return: The rows of the report.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(team, int | None)

        request = records_players(team)
        return self._get_model(request, ResultSet)

    def playoff_series(self, *, series: str | None = None, season: int | None = None) -> ResultSet:
        """
        A method that returns the playoff series.

        :param series: The title of the series, or None for all series.
        :param season: The season, such as 20252026, or None for all seasons.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(series, str | None)
        assert isinstance(season, int | None)

        request = records_playoff_series(series, season)
        return self._get_model(request, ResultSet)

    def trophies(self) -> ResultSet:
        """A method that returns the trophies of the league."""

        request = records_trophies()
        return self._get_model(request, ResultSet)


class AsyncRecords(AsyncResource):
    """A class for the asynchronous endpoints of the records API."""

    async def all_time_record(
        self, franchise: int | None = None, game_type: GameType | int | None = None
    ) -> ResultSet:
        """
        A method that returns the record of a franchise against each opponent.

        :param franchise: The ID of the franchise, or None for all franchises.
        :param game_type: The type of game, or None for all types.
        :return: The rows of the report.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(game_type, int | None)

        request = records_versus_franchise(RecordsEndpoint.ALL_TIME_RECORD, franchise, game_type)
        return await self._get_model(request, ResultSet)

    async def attendance(self) -> ResultSet:
        """A method that returns the attendance of each season."""

        request = records_attendance()
        return await self._get_model(request, ResultSet)

    async def draft(self, *, team: int | None = None, year: int | None = None) -> ResultSet:
        """
        A method that returns the draft picks of a team or year.

        :param team: The ID of the team that drafted the players, or None for all teams.
        :param year: The year of the draft, or None for all years.
        :return: The rows of the report.
        :raises InvalidIdentifierError: If the ID or the year is not a positive integer.
        """

        assert isinstance(team, int | None)
        assert isinstance(year, int | None)

        request = records_draft(team, year)
        return await self._get_model(request, ResultSet)

    async def franchise_details(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the details of each franchise, such as the coaches and
        captains.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_DETAILS, franchise, team, season, sort, order
        )

        return await self._get_model(request, ResultSet)

    async def franchise_goalie_records(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the records of the goalies of each franchise.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_GOALIE_RECORDS, franchise, team, season, sort, order
        )

        return await self._get_model(request, ResultSet)

    async def franchise_season_records(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the records of each franchise for a single season.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_SEASON_RECORDS, franchise, team, season, sort, order
        )

        return await self._get_model(request, ResultSet)

    async def franchise_season_results(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the results of each franchise for each season.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_SEASON_RESULTS, franchise, team, season, sort, order
        )

        return await self._get_model(request, ResultSet)

    async def franchise_skater_records(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the records of the skaters of each franchise.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_SKATER_RECORDS, franchise, team, season, sort, order
        )

        return await self._get_model(request, ResultSet)

    async def franchise_team_totals(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the totals of each franchise for all seasons.

        The arguments are the same as those of `franchises`.

        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISE_TEAM_TOTALS, franchise, team, season, sort, order
        )

        return await self._get_model(request, ResultSet)

    async def franchises(
        self,
        *,
        franchise: int | None = None,
        team: int | None = None,
        season: int | None = None,
        sort: str | None = None,
        order: SortDirection | str | None = None,
    ) -> ResultSet:
        """
        A method that returns the franchises of the league.

        :param franchise: The ID of the franchise.
        :param team: The ID of the most recent team of the franchise.
        :param season: The season, such as 20252026.
        :param sort: The name of the property to sort by.
        :param order: The sort direction, such as ASC or DESC.
        :return: The rows of the report.
        :raises InvalidIdentifierError: If an ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(franchise, int | None)
        assert isinstance(team, int | None)
        assert isinstance(season, int | None)
        assert isinstance(sort, str | None)
        assert isinstance(order, str | None)

        request = records_franchise_report(
            RecordsEndpoint.FRANCHISES, franchise, team, season, sort, order
        )

        return await self._get_model(request, ResultSet)

    async def milestone(self, name: Milestone) -> ResultSet:
        """
        A method that returns the players who have reached a milestone.

        :param name: The milestone.
        :return: The rows of the report.
        """

        assert isinstance(name, Milestone)

        request = records_milestone(name)
        return await self._get_model(request, ResultSet)

    async def officials(self, active: bool | None = None) -> ResultSet:
        """
        A method that returns the officials of the league.

        :param active: True for active officials, False for inactive officials or None
            for all officials.
        :return: The rows of the report.
        """

        request = records_officials(active)
        return await self._get_model(request, ResultSet)

    async def players(self, team: int | None = None) -> ResultSet:
        """
        A method that returns the players of a team.

        :param team: The ID of the team, or None for all players.
        :return: The rows of the report.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(team, int | None)

        request = records_players(team)
        return await self._get_model(request, ResultSet)

    async def playoff_series(
        self, *, series: str | None = None, season: int | None = None
    ) -> ResultSet:
        """
        A method that returns the playoff series.

        :param series: The title of the series, or None for all series.
        :param season: The season, such as 20252026, or None for all seasons.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(series, str | None)
        assert isinstance(season, int | None)

        request = records_playoff_series(series, season)
        return await self._get_model(request, ResultSet)

    async def trophies(self) -> ResultSet:
        """A method that returns the trophies of the league."""

        request = records_trophies()
        return await self._get_model(request, ResultSet)
