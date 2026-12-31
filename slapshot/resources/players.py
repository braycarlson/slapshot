from __future__ import annotations

from typing_extensions import Any

from slapshot.endpoints import SearchEndpoint, WebEndpoint
from slapshot.enums import GameType
from slapshot.exceptions import InvalidQueryError
from slapshot.models import PlayerLanding, PlayerSearchResult
from slapshot.request import Request, request_build
from slapshot.resource import AsyncResource, SyncResource
from slapshot.validation import identifier_validate, pagination_validate, season_validate


LEADERS_LIMIT_DEFAULT = 5
SEARCH_LIMIT_DEFAULT = 20


def goalie_leaders(
    season: int | None, game_type: GameType | int, categories: str | None, limit: int
) -> Request:
    assert isinstance(season, int | None)
    assert isinstance(game_type, int)
    assert isinstance(categories, str | None)
    assert isinstance(limit, int)

    pagination_validate(limit, 0)

    params = {'categories': categories, 'limit': limit}

    if season is None:
        return request_build(WebEndpoint.GOALIE_LEADERS_CURRENT, params)

    season_validate(season)

    url = WebEndpoint.GOALIE_LEADERS.format(season=season, game_type=game_type)
    return request_build(url, params)


def player_game_log(player: int, season: int | None, game_type: GameType | int) -> Request:
    assert isinstance(player, int)
    assert isinstance(season, int | None)
    assert isinstance(game_type, int)

    identifier_validate(player, name='player')

    if season is None:
        url = WebEndpoint.PLAYER_GAME_LOG_NOW.format(player=player)
        return request_build(url)

    season_validate(season)

    url = WebEndpoint.PLAYER_GAME_LOG.format(player=player, season=season, game_type=game_type)
    return request_build(url)


def player_landing(player: int) -> Request:
    assert isinstance(player, int)

    identifier_validate(player, name='player')

    url = WebEndpoint.PLAYER_LANDING.format(player=player)
    return request_build(url)


def player_search(query: str, limit: int, active: bool | None, culture: str) -> Request:
    assert isinstance(query, str)
    assert isinstance(limit, int)
    assert len(culture) > 0

    if not query:
        raise InvalidQueryError

    pagination_validate(limit, 0)

    return request_build(
        SearchEndpoint.PLAYER, {'culture': culture, 'q': query, 'limit': limit, 'active': active}
    )


def player_spotlight() -> Request:
    return request_build(WebEndpoint.PLAYER_SPOTLIGHT)


def skater_leaders(
    season: int | None, game_type: GameType | int, categories: str | None, limit: int
) -> Request:
    assert isinstance(season, int | None)
    assert isinstance(game_type, int)
    assert isinstance(categories, str | None)
    assert isinstance(limit, int)

    pagination_validate(limit, 0)

    params = {'categories': categories, 'limit': limit}

    if season is None:
        return request_build(WebEndpoint.SKATER_LEADERS_CURRENT, params)

    season_validate(season)

    url = WebEndpoint.SKATER_LEADERS.format(season=season, game_type=game_type)
    return request_build(url, params)


class Players(SyncResource):
    """A class for the player endpoints of the web and search APIs."""

    def game_log(
        self,
        player: int,
        *,
        season: int | None = None,
        game_type: GameType | int = GameType.REGULAR,
    ) -> Any:
        """
        A method that returns the statistics of a player for each game of a season.

        :param player: The ID of the player.
        :param season: The season, such as 20252026, or None for the current season.
        :param game_type: The type of game. It is ignored if the season is None.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(player, int)
        assert isinstance(season, int | None)
        assert isinstance(game_type, int)

        request = player_game_log(player, season, game_type)
        return self._get(request)

    def goalie_leaders(
        self,
        *,
        season: int | None = None,
        game_type: GameType | int = GameType.REGULAR,
        categories: str | None = None,
        limit: int = LEADERS_LIMIT_DEFAULT,
    ) -> Any:
        """
        A method that returns the goalies who lead each category.

        :param season: The season, such as 20252026, or None for the current season.
        :param game_type: The type of game. It is ignored if the season is None.
        :param categories: The categories separated by commas, or None for all
            categories.
        :param limit: The maximum number of goalies in each category.
        :return: The decoded JSON.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(season, int | None)
        assert isinstance(game_type, int)
        assert isinstance(categories, str | None)
        assert isinstance(limit, int)

        request = goalie_leaders(season, game_type, categories, limit)
        return self._get(request)

    def landing(self, player: int) -> PlayerLanding:
        """
        A method that returns the profile of a player.

        :param player: The ID of the player.
        :return: The profile of the player.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(player, int)

        request = player_landing(player)
        return self._get_model(request, PlayerLanding)

    def search(
        self,
        query: str,
        *,
        limit: int = SEARCH_LIMIT_DEFAULT,
        active: bool | None = None,
        culture: str = 'en-us',
    ) -> list[PlayerSearchResult]:
        """
        A method that searches for players by name.

        :param query: The name to search for.
        :param limit: The maximum number of players.
        :param active: True for active players, False for inactive players or None for
            all players.
        :param culture: The language and region of the search, such as en-us.
        :return: The players whose name matches the query.
        :raises InvalidQueryError: If the query is empty.
        :raises InvalidLimitError: If the limit is not a positive integer.
        """

        assert isinstance(query, str)
        assert isinstance(limit, int)
        assert len(culture) > 0

        request = player_search(query, limit, active, culture)
        return self._get_model(request, list[PlayerSearchResult])

    def skater_leaders(
        self,
        *,
        season: int | None = None,
        game_type: GameType | int = GameType.REGULAR,
        categories: str | None = None,
        limit: int = LEADERS_LIMIT_DEFAULT,
    ) -> Any:
        """
        A method that returns the skaters who lead each category.

        :param season: The season, such as 20252026, or None for the current season.
        :param game_type: The type of game. It is ignored if the season is None.
        :param categories: The categories separated by commas, or None for all
            categories.
        :param limit: The maximum number of skaters in each category.
        :return: The decoded JSON.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(season, int | None)
        assert isinstance(game_type, int)
        assert isinstance(categories, str | None)
        assert isinstance(limit, int)

        request = skater_leaders(season, game_type, categories, limit)
        return self._get(request)

    def spotlight(self) -> Any:
        """A method that returns the players that are featured by the NHL."""

        request = player_spotlight()
        return self._get(request)


class AsyncPlayers(AsyncResource):
    """A class for the asynchronous player endpoints of the web and search APIs."""

    async def game_log(
        self,
        player: int,
        *,
        season: int | None = None,
        game_type: GameType | int = GameType.REGULAR,
    ) -> Any:
        """
        A method that returns the statistics of a player for each game of a season.

        :param player: The ID of the player.
        :param season: The season, such as 20252026, or None for the current season.
        :param game_type: The type of game. It is ignored if the season is None.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(player, int)
        assert isinstance(season, int | None)
        assert isinstance(game_type, int)

        request = player_game_log(player, season, game_type)
        return await self._get(request)

    async def goalie_leaders(
        self,
        *,
        season: int | None = None,
        game_type: GameType | int = GameType.REGULAR,
        categories: str | None = None,
        limit: int = LEADERS_LIMIT_DEFAULT,
    ) -> Any:
        """
        A method that returns the goalies who lead each category.

        :param season: The season, such as 20252026, or None for the current season.
        :param game_type: The type of game. It is ignored if the season is None.
        :param categories: The categories separated by commas, or None for all
            categories.
        :param limit: The maximum number of goalies in each category.
        :return: The decoded JSON.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(season, int | None)
        assert isinstance(game_type, int)
        assert isinstance(categories, str | None)
        assert isinstance(limit, int)

        request = goalie_leaders(season, game_type, categories, limit)
        return await self._get(request)

    async def landing(self, player: int) -> PlayerLanding:
        """
        A method that returns the profile of a player.

        :param player: The ID of the player.
        :return: The profile of the player.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(player, int)

        request = player_landing(player)
        return await self._get_model(request, PlayerLanding)

    async def search(
        self,
        query: str,
        *,
        limit: int = SEARCH_LIMIT_DEFAULT,
        active: bool | None = None,
        culture: str = 'en-us',
    ) -> list[PlayerSearchResult]:
        """
        A method that searches for players by name.

        :param query: The name to search for.
        :param limit: The maximum number of players.
        :param active: True for active players, False for inactive players or None for
            all players.
        :param culture: The language and region of the search, such as en-us.
        :return: The players whose name matches the query.
        :raises InvalidQueryError: If the query is empty.
        :raises InvalidLimitError: If the limit is not a positive integer.
        """

        assert isinstance(query, str)
        assert isinstance(limit, int)
        assert len(culture) > 0

        request = player_search(query, limit, active, culture)
        return await self._get_model(request, list[PlayerSearchResult])

    async def skater_leaders(
        self,
        *,
        season: int | None = None,
        game_type: GameType | int = GameType.REGULAR,
        categories: str | None = None,
        limit: int = LEADERS_LIMIT_DEFAULT,
    ) -> Any:
        """
        A method that returns the skaters who lead each category.

        :param season: The season, such as 20252026, or None for the current season.
        :param game_type: The type of game. It is ignored if the season is None.
        :param categories: The categories separated by commas, or None for all
            categories.
        :param limit: The maximum number of skaters in each category.
        :return: The decoded JSON.
        :raises InvalidLimitError: If the limit is not a positive integer.
        :raises InvalidSeasonError: If the season is not two consecutive years.
        """

        assert isinstance(season, int | None)
        assert isinstance(game_type, int)
        assert isinstance(categories, str | None)
        assert isinstance(limit, int)

        request = skater_leaders(season, game_type, categories, limit)
        return await self._get(request)

    async def spotlight(self) -> Any:
        """A method that returns the players that are featured by the NHL."""

        request = player_spotlight()
        return await self._get(request)
