from __future__ import annotations

from typing_extensions import Any, Sequence, TypedDict, Unpack

from slapshot.endpoints import StatsEndpoint
from slapshot.enums import GameType, Language, SortDirection
from slapshot.models import ResultSet
from slapshot.request import Request, cayenne_build, request_build, sort_build
from slapshot.resource import AsyncResource, SyncResource
from slapshot.validation import pagination_validate, season_validate


REPORT_LIMIT_DEFAULT = 50

GOALIE_SORT_DEFAULT = ({'property': 'wins', 'direction': SortDirection.DESCENDING},)
SKATER_SORT_DEFAULT = ({'property': 'points', 'direction': SortDirection.DESCENDING},)
TEAM_SORT_DEFAULT = ({'property': 'points', 'direction': SortDirection.DESCENDING},)


class ReportOptions(TypedDict, total=False):
    season: int | None
    game_type: GameType | int | None
    sort: str | Sequence[dict[str, str]] | None
    limit: int
    start: int
    aggregate: bool
    game: bool
    cayenne: str | dict[str, Any] | None


def stats_config(language: Language | str) -> Request:
    assert len(language) > 0

    url = StatsEndpoint.CONFIG.format(language=language)
    return request_build(url)


def stats_franchises(language: Language | str) -> Request:
    assert len(language) > 0

    url = StatsEndpoint.FRANCHISES.format(language=language)
    return request_build(url)


def stats_glossary(language: Language | str) -> Request:
    assert len(language) > 0

    url = StatsEndpoint.GLOSSARY.format(language=language)
    return request_build(url)


def stats_report(
    language: Language | str,
    subject: str,
    report: str,
    **options: Unpack[ReportOptions],
) -> Request:
    assert len(language) > 0
    assert len(subject) > 0
    assert len(report) > 0

    unexpected = options.keys() - ReportOptions.__optional_keys__

    if unexpected:
        message = f'unexpected keyword arguments: {", ".join(sorted(unexpected))}'
        raise TypeError(message)

    season = options.get('season')
    limit = options.get('limit', REPORT_LIMIT_DEFAULT)
    start = options.get('start', 0)
    cayenne = options.get('cayenne')

    if season is not None:
        season_validate(season)

    pagination_validate(limit, start)

    if isinstance(cayenne, str):
        expression = cayenne
    else:
        conditions: dict[str, Any] = {'seasonId': season, 'gameTypeId': options.get('game_type')}

        if cayenne is not None:
            conditions.update(cayenne)

        expression = cayenne_build(conditions)

    url = StatsEndpoint.REPORT.format(language=language, subject=subject, report=report)

    aggregate_flag = 'true' if options.get('aggregate') else None
    game_flag = 'true' if options.get('game') else None

    return request_build(
        url,
        {
            'limit': limit,
            'start': start,
            'sort': sort_build(options.get('sort')),
            'isAggregate': aggregate_flag,
            'isGame': game_flag,
            'cayenneExp': expression,
        },
    )


def stats_seasons(language: Language | str) -> Request:
    assert len(language) > 0

    url = StatsEndpoint.SEASONS.format(language=language)
    return request_build(url)


class Stats(SyncResource):
    """A class for the endpoints of the stats API."""

    def config(self, language: Language | str = Language.ENGLISH) -> Any:
        """
        A method that returns the columns of each report.

        :param language: The language of the response.
        :return: The decoded JSON.
        """

        assert len(language) > 0

        request = stats_config(language)
        return self._get(request)

    def franchises(self, language: Language | str = Language.ENGLISH) -> ResultSet:
        """
        A method that returns the franchises of the league.

        :param language: The language of the response.
        :return: The franchises.
        """

        assert len(language) > 0

        request = stats_franchises(language)
        return self._get_model(request, ResultSet)

    def glossary(self, language: Language | str = Language.ENGLISH) -> ResultSet:
        """
        A method that returns the definitions of the statistics.

        :param language: The language of the response.
        :return: The definitions.
        """

        assert len(language) > 0

        request = stats_glossary(language)
        return self._get_model(request, ResultSet)

    def goalies(
        self,
        report: str = 'summary',
        *,
        language: Language | str = Language.ENGLISH,
        **options: Unpack[ReportOptions],
    ) -> ResultSet:
        """
        A method that returns a report about goalies, sorted by wins.

        The keyword arguments are the same as those of `report`.

        :param report: The name of the report, such as summary or bios.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidStartError: If the start is negative.
        :raises InvalidCayenneValueError: If a filter contains a double quote.
        """

        assert len(report) > 0
        assert len(language) > 0

        if options.get('sort') is None:
            options['sort'] = GOALIE_SORT_DEFAULT

        request = stats_report(language, 'goalie', report, **options)
        return self._get_model(request, ResultSet)

    def report(
        self,
        subject: str,
        report: str,
        *,
        language: Language | str = Language.ENGLISH,
        **options: Unpack[ReportOptions],
    ) -> ResultSet:
        """
        A method that returns a report about a subject.

        :param subject: The subject of the report, such as skater, goalie or team.
        :param report: The name of the report, such as summary or bios.
        :param season: The season, such as 20252026.
        :param game_type: The type of game.
        :param sort: The name of a property, or a sequence of dictionaries with a
            property and a direction.
        :param limit: The maximum number of rows.
        :param start: The index of the first row.
        :param aggregate: Whether the seasons of a player or team are combined into one
            row.
        :param game: Whether there is a row for each game.
        :param cayenne: A dictionary of additional filters, or a cayenne expression that
            replaces all of the filters.
        :param language: The language of the response.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidStartError: If the start is negative.
        :raises InvalidCayenneValueError: If a filter contains a double quote.
        """

        assert len(subject) > 0
        assert len(report) > 0
        assert len(language) > 0

        request = stats_report(language, subject, report, **options)
        return self._get_model(request, ResultSet)

    def seasons(self, language: Language | str = Language.ENGLISH) -> ResultSet:
        """
        A method that returns the seasons of the league.

        :param language: The language of the response.
        :return: The seasons.
        """

        assert len(language) > 0

        request = stats_seasons(language)
        return self._get_model(request, ResultSet)

    def skaters(
        self,
        report: str = 'summary',
        *,
        language: Language | str = Language.ENGLISH,
        **options: Unpack[ReportOptions],
    ) -> ResultSet:
        """
        A method that returns a report about skaters, sorted by points.

        The keyword arguments are the same as those of `report`.

        :param report: The name of the report, such as summary or bios.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidStartError: If the start is negative.
        :raises InvalidCayenneValueError: If a filter contains a double quote.
        """

        assert len(report) > 0
        assert len(language) > 0

        if options.get('sort') is None:
            options['sort'] = SKATER_SORT_DEFAULT

        request = stats_report(language, 'skater', report, **options)
        return self._get_model(request, ResultSet)

    def teams(
        self,
        report: str = 'summary',
        *,
        language: Language | str = Language.ENGLISH,
        **options: Unpack[ReportOptions],
    ) -> ResultSet:
        """
        A method that returns a report about teams, sorted by points.

        The keyword arguments are the same as those of `report`.

        :param report: The name of the report, such as summary.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidStartError: If the start is negative.
        :raises InvalidCayenneValueError: If a filter contains a double quote.
        """

        assert len(report) > 0
        assert len(language) > 0

        if options.get('sort') is None:
            options['sort'] = TEAM_SORT_DEFAULT

        request = stats_report(language, 'team', report, **options)
        return self._get_model(request, ResultSet)


class AsyncStats(AsyncResource):
    """A class for the asynchronous endpoints of the stats API."""

    async def config(self, language: Language | str = Language.ENGLISH) -> Any:
        """
        A method that returns the columns of each report.

        :param language: The language of the response.
        :return: The decoded JSON.
        """

        assert len(language) > 0

        request = stats_config(language)
        return await self._get(request)

    async def franchises(self, language: Language | str = Language.ENGLISH) -> ResultSet:
        """
        A method that returns the franchises of the league.

        :param language: The language of the response.
        :return: The franchises.
        """

        assert len(language) > 0

        request = stats_franchises(language)
        return await self._get_model(request, ResultSet)

    async def glossary(self, language: Language | str = Language.ENGLISH) -> ResultSet:
        """
        A method that returns the definitions of the statistics.

        :param language: The language of the response.
        :return: The definitions.
        """

        assert len(language) > 0

        request = stats_glossary(language)
        return await self._get_model(request, ResultSet)

    async def goalies(
        self,
        report: str = 'summary',
        *,
        language: Language | str = Language.ENGLISH,
        **options: Unpack[ReportOptions],
    ) -> ResultSet:
        """
        A method that returns a report about goalies, sorted by wins.

        The keyword arguments are the same as those of `report`.

        :param report: The name of the report, such as summary or bios.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidStartError: If the start is negative.
        :raises InvalidCayenneValueError: If a filter contains a double quote.
        """

        assert len(report) > 0
        assert len(language) > 0

        if options.get('sort') is None:
            options['sort'] = GOALIE_SORT_DEFAULT

        request = stats_report(language, 'goalie', report, **options)
        return await self._get_model(request, ResultSet)

    async def report(
        self,
        subject: str,
        report: str,
        *,
        language: Language | str = Language.ENGLISH,
        **options: Unpack[ReportOptions],
    ) -> ResultSet:
        """
        A method that returns a report about a subject.

        :param subject: The subject of the report, such as skater, goalie or team.
        :param report: The name of the report, such as summary or bios.
        :param season: The season, such as 20252026.
        :param game_type: The type of game.
        :param sort: The name of a property, or a sequence of dictionaries with a
            property and a direction.
        :param limit: The maximum number of rows.
        :param start: The index of the first row.
        :param aggregate: Whether the seasons of a player or team are combined into one
            row.
        :param game: Whether there is a row for each game.
        :param cayenne: A dictionary of additional filters, or a cayenne expression that
            replaces all of the filters.
        :param language: The language of the response.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidStartError: If the start is negative.
        :raises InvalidCayenneValueError: If a filter contains a double quote.
        """

        assert len(subject) > 0
        assert len(report) > 0
        assert len(language) > 0

        request = stats_report(language, subject, report, **options)
        return await self._get_model(request, ResultSet)

    async def seasons(self, language: Language | str = Language.ENGLISH) -> ResultSet:
        """
        A method that returns the seasons of the league.

        :param language: The language of the response.
        :return: The seasons.
        """

        assert len(language) > 0

        request = stats_seasons(language)
        return await self._get_model(request, ResultSet)

    async def skaters(
        self,
        report: str = 'summary',
        *,
        language: Language | str = Language.ENGLISH,
        **options: Unpack[ReportOptions],
    ) -> ResultSet:
        """
        A method that returns a report about skaters, sorted by points.

        The keyword arguments are the same as those of `report`.

        :param report: The name of the report, such as summary or bios.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidStartError: If the start is negative.
        :raises InvalidCayenneValueError: If a filter contains a double quote.
        """

        assert len(report) > 0
        assert len(language) > 0

        if options.get('sort') is None:
            options['sort'] = SKATER_SORT_DEFAULT

        request = stats_report(language, 'skater', report, **options)
        return await self._get_model(request, ResultSet)

    async def teams(
        self,
        report: str = 'summary',
        *,
        language: Language | str = Language.ENGLISH,
        **options: Unpack[ReportOptions],
    ) -> ResultSet:
        """
        A method that returns a report about teams, sorted by points.

        The keyword arguments are the same as those of `report`.

        :param report: The name of the report, such as summary.
        :return: The rows of the report.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidStartError: If the start is negative.
        :raises InvalidCayenneValueError: If a filter contains a double quote.
        """

        assert len(report) > 0
        assert len(language) > 0

        if options.get('sort') is None:
            options['sort'] = TEAM_SORT_DEFAULT

        request = stats_report(language, 'team', report, **options)
        return await self._get_model(request, ResultSet)
