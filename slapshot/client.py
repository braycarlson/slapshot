from __future__ import annotations

import json
import warnings

import httpx
import msgspec

from typing_extensions import Any, Self, TypeVar

from slapshot.exceptions import (
    InvalidTimeoutError,
    NHLConnectionError,
    NHLTimeoutError,
    ResponseDecodeError,
    UnexpectedContentTypeError,
    error_from_response,
)
from slapshot.introspect import UnknownFieldWarning, unknown_fields
from slapshot.request import Request
from slapshot.resources.draft import AsyncDraft, Draft
from slapshot.resources.games import AsyncGames, Games
from slapshot.resources.players import AsyncPlayers, Players
from slapshot.resources.records import AsyncRecords, Records
from slapshot.resources.schedule import AsyncSchedule, Schedule
from slapshot.resources.standings import AsyncStandings, Standings
from slapshot.resources.stats import AsyncStats, Stats
from slapshot.resources.teams import AsyncTeams, Teams
from slapshot.version import __version__


T = TypeVar('T')

TIMEOUT_SECONDS_DEFAULT = 30.0


def response_raise(response: httpx.Response) -> None:
    if response.status_code >= 400:
        raise error_from_response(response)


def response_process(response: httpx.Response) -> Any:
    assert isinstance(response, httpx.Response)

    response_raise(response)

    content_type = response.headers.get('content-type', '')

    if 'application/json' not in content_type:
        raise UnexpectedContentTypeError(content_type, str(response.request.url))

    try:
        payload = response.json()
    except json.JSONDecodeError as exception:
        raise ResponseDecodeError(str(response.request.url)) from exception

    return payload


def warn_unknown(response: httpx.Response, model: Any) -> None:
    assert response.status_code < 400
    assert model is not None

    raw = msgspec.json.decode(response.content)
    missing = unknown_fields(raw, model)

    if missing:
        name = getattr(model, '__name__', str(model))
        warnings.warn(
            f'{response.request.url}: response has fields not defined in {name}: {missing}',
            UnknownFieldWarning,
            stacklevel=2,
        )


class NHL:
    """
    A class for a synchronous client of the NHL API.

    The resources are attributes of the client, such as `client.standings`. A request
    that fails raises a subclass of `NHLError`.
    """

    def __init__(
        self,
        *,
        timeout: float = TIMEOUT_SECONDS_DEFAULT,
        client: httpx.Client | None = None,
        warn_unknown_fields: bool = False,
    ) -> None:
        """
        A method that creates a client.

        :param timeout: The timeout of a request in seconds. It must be greater than
            zero.
        :param client: An httpx client to use for the requests. It is not closed by
            slapshot.
        :param warn_unknown_fields: Whether to issue an `UnknownFieldWarning` when a
            response contains a field that is not in its model.
        :raises InvalidTimeoutError: If the timeout is not greater than zero.
        """

        if timeout <= 0:
            raise InvalidTimeoutError(timeout)

        assert isinstance(client, httpx.Client | None)

        self._warn_unknown_fields = warn_unknown_fields
        self._autoclose = client is None

        if client is None:
            headers = {'User-Agent': f'slapshot/{__version__}'}
            self._client = httpx.Client(follow_redirects=True, timeout=timeout, headers=headers)
        else:
            self._client = client

        self.draft = Draft(self)
        self.games = Games(self)
        self.players = Players(self)
        self.records = Records(self)
        self.schedule = Schedule(self)
        self.standings = Standings(self)
        self.stats = Stats(self)
        self.teams = Teams(self)

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def close(self) -> None:
        """A method that closes the httpx client if it was created by slapshot."""

        if self._autoclose:
            self._client.close()

    def get(self, request: Request) -> Any:
        """
        A method that sends a request and returns the decoded JSON.

        :param request: The request to send.
        :return: The decoded JSON.
        :raises NHLTimeoutError: If the request times out.
        :raises NHLConnectionError: If the connection fails.
        :raises APIStatusError: If the status is 400 or greater.
        :raises UnexpectedContentTypeError: If the response is not JSON.
        :raises ResponseDecodeError: If the response cannot be decoded.
        """

        assert isinstance(request, Request)

        try:
            response = self._client.get(request.url, params=request.params)
        except httpx.TimeoutException as exception:
            raise NHLTimeoutError(str(exception)) from exception
        except httpx.TransportError as exception:
            raise NHLConnectionError(str(exception)) from exception

        return response_process(response)

    def get_model(self, request: Request, model: type[T]) -> T:
        """
        A method that sends a request and decodes the response into a model.

        :param request: The request to send.
        :param model: The type of the model.
        :return: An instance of the model.
        :raises NHLTimeoutError: If the request times out.
        :raises NHLConnectionError: If the connection fails.
        :raises APIStatusError: If the status is 400 or greater.
        :raises ResponseDecodeError: If the response does not match the model.
        """

        assert isinstance(request, Request)
        assert model is not None

        try:
            response = self._client.get(request.url, params=request.params)
        except httpx.TimeoutException as exception:
            raise NHLTimeoutError(str(exception)) from exception
        except httpx.TransportError as exception:
            raise NHLConnectionError(str(exception)) from exception

        response_raise(response)

        try:
            model_value = msgspec.json.decode(response.content, type=model)
        except msgspec.MsgspecError as exception:
            raise ResponseDecodeError(str(response.request.url)) from exception

        if self._warn_unknown_fields:
            warn_unknown(response, model)

        return model_value


class AsyncNHL:
    """
    A class for an asynchronous client of the NHL API.

    It has the same resources and methods as `NHL`. The methods must be awaited.
    """

    def __init__(
        self,
        *,
        timeout: float = TIMEOUT_SECONDS_DEFAULT,
        client: httpx.AsyncClient | None = None,
        warn_unknown_fields: bool = False,
    ) -> None:
        """
        A method that creates a client.

        :param timeout: The timeout of a request in seconds. It must be greater than
            zero.
        :param client: An httpx client to use for the requests. It is not closed by
            slapshot.
        :param warn_unknown_fields: Whether to issue an `UnknownFieldWarning` when a
            response contains a field that is not in its model.
        :raises InvalidTimeoutError: If the timeout is not greater than zero.
        """

        if timeout <= 0:
            raise InvalidTimeoutError(timeout)

        assert isinstance(client, httpx.AsyncClient | None)

        self._warn_unknown_fields = warn_unknown_fields
        self._autoclose = client is None

        if client is None:
            headers = {'User-Agent': f'slapshot/{__version__}'}

            self._client = httpx.AsyncClient(
                follow_redirects=True, timeout=timeout, headers=headers
            )
        else:
            self._client = client

        self.draft = AsyncDraft(self)
        self.games = AsyncGames(self)
        self.players = AsyncPlayers(self)
        self.records = AsyncRecords(self)
        self.schedule = AsyncSchedule(self)
        self.standings = AsyncStandings(self)
        self.stats = AsyncStats(self)
        self.teams = AsyncTeams(self)

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()

    async def close(self) -> None:
        """A method that closes the httpx client if it was created by slapshot."""

        if self._autoclose:
            await self._client.aclose()

    async def get(self, request: Request) -> Any:
        """
        A method that sends a request and returns the decoded JSON.

        :param request: The request to send.
        :return: The decoded JSON.
        :raises NHLTimeoutError: If the request times out.
        :raises NHLConnectionError: If the connection fails.
        :raises APIStatusError: If the status is 400 or greater.
        :raises UnexpectedContentTypeError: If the response is not JSON.
        :raises ResponseDecodeError: If the response cannot be decoded.
        """

        assert isinstance(request, Request)

        try:
            response = await self._client.get(request.url, params=request.params)
        except httpx.TimeoutException as exception:
            raise NHLTimeoutError(str(exception)) from exception
        except httpx.TransportError as exception:
            raise NHLConnectionError(str(exception)) from exception

        return response_process(response)

    async def get_model(self, request: Request, model: type[T]) -> T:
        """
        A method that sends a request and decodes the response into a model.

        :param request: The request to send.
        :param model: The type of the model.
        :return: An instance of the model.
        :raises NHLTimeoutError: If the request times out.
        :raises NHLConnectionError: If the connection fails.
        :raises APIStatusError: If the status is 400 or greater.
        :raises ResponseDecodeError: If the response does not match the model.
        """

        assert isinstance(request, Request)
        assert model is not None

        try:
            response = await self._client.get(request.url, params=request.params)
        except httpx.TimeoutException as exception:
            raise NHLTimeoutError(str(exception)) from exception
        except httpx.TransportError as exception:
            raise NHLConnectionError(str(exception)) from exception

        response_raise(response)

        try:
            model_value = msgspec.json.decode(response.content, type=model)
        except msgspec.MsgspecError as exception:
            raise ResponseDecodeError(str(response.request.url)) from exception

        if self._warn_unknown_fields:
            warn_unknown(response, model)

        return model_value
