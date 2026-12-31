from __future__ import annotations

from typing_extensions import Any

from slapshot.endpoints import WebEndpoint
from slapshot.request import Request, request_build
from slapshot.resource import AsyncResource, SyncResource
from slapshot.validation import date_validate, identifier_validate


def game_boxscore(game: int) -> Request:
    assert isinstance(game, int)

    identifier_validate(game, name='game')

    url = WebEndpoint.GAME_BOXSCORE.format(game=game)
    return request_build(url)


def game_landing(game: int) -> Request:
    assert isinstance(game, int)

    identifier_validate(game, name='game')

    url = WebEndpoint.GAME_LANDING.format(game=game)
    return request_build(url)


def game_play_by_play(game: int) -> Request:
    assert isinstance(game, int)

    identifier_validate(game, name='game')

    url = WebEndpoint.GAME_PLAY_BY_PLAY.format(game=game)
    return request_build(url)


def game_right_rail(game: int) -> Request:
    assert isinstance(game, int)

    identifier_validate(game, name='game')

    url = WebEndpoint.GAME_RIGHT_RAIL.format(game=game)
    return request_build(url)


def game_story(game: int) -> Request:
    assert isinstance(game, int)

    identifier_validate(game, name='game')

    url = WebEndpoint.GAME_STORY.format(game=game)
    return request_build(url)


def scoreboard_now() -> Request:
    return request_build(WebEndpoint.SCOREBOARD_NOW)


def scores_by_date(date: str | None) -> Request:
    assert isinstance(date, str | None)

    if date is None:
        return request_build(WebEndpoint.SCORES_NOW)

    date_validate(date)

    url = WebEndpoint.SCORES_BY_DATE.format(date=date)
    return request_build(url)


class Games(SyncResource):
    """A class for the game endpoints of the web API."""

    def boxscore(self, game: int) -> Any:
        """
        A method that returns the boxscore of a game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_boxscore(game)
        return self._get(request)

    def landing(self, game: int) -> Any:
        """
        A method that returns the summary of a game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_landing(game)
        return self._get(request)

    def play_by_play(self, game: int) -> Any:
        """
        A method that returns the plays of a game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_play_by_play(game)
        return self._get(request)

    def right_rail(self, game: int) -> Any:
        """
        A method that returns the linescore, team statistics and season series of a
        game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_right_rail(game)
        return self._get(request)

    def scoreboard(self) -> Any:
        """A method that returns the current scoreboard."""

        request = scoreboard_now()
        return self._get(request)

    def scores(self, date: str | None = None) -> Any:
        """
        A method that returns the scores of the games on a date.

        :param date: The date in the format YYYY-MM-DD, or None for the current date.
        :return: The decoded JSON.
        :raises InvalidDateError: If the date does not have this format.
        """

        assert isinstance(date, str | None)

        request = scores_by_date(date)
        return self._get(request)

    def story(self, game: int) -> Any:
        """
        A method that returns the story of a game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_story(game)
        return self._get(request)


class AsyncGames(AsyncResource):
    """A class for the asynchronous game endpoints of the web API."""

    async def boxscore(self, game: int) -> Any:
        """
        A method that returns the boxscore of a game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_boxscore(game)
        return await self._get(request)

    async def landing(self, game: int) -> Any:
        """
        A method that returns the summary of a game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_landing(game)
        return await self._get(request)

    async def play_by_play(self, game: int) -> Any:
        """
        A method that returns the plays of a game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_play_by_play(game)
        return await self._get(request)

    async def right_rail(self, game: int) -> Any:
        """
        A method that returns the linescore, team statistics and season series of a
        game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_right_rail(game)
        return await self._get(request)

    async def scoreboard(self) -> Any:
        """A method that returns the current scoreboard."""

        request = scoreboard_now()
        return await self._get(request)

    async def scores(self, date: str | None = None) -> Any:
        """
        A method that returns the scores of the games on a date.

        :param date: The date in the format YYYY-MM-DD, or None for the current date.
        :return: The decoded JSON.
        :raises InvalidDateError: If the date does not have this format.
        """

        assert isinstance(date, str | None)

        request = scores_by_date(date)
        return await self._get(request)

    async def story(self, game: int) -> Any:
        """
        A method that returns the story of a game.

        :param game: The ID of the game.
        :return: The decoded JSON.
        :raises InvalidIdentifierError: If the ID is not a positive integer.
        """

        assert isinstance(game, int)

        request = game_story(game)
        return await self._get(request)
