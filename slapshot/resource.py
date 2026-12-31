from __future__ import annotations

from typing_extensions import Any, Protocol, TypeVar

from slapshot.request import Request


T = TypeVar('T')


class SyncRequester(Protocol):
    """A protocol for a class that sends synchronous requests."""

    def get(self, request: Request) -> Any: ...

    def get_model(self, request: Request, model: type[T]) -> T: ...


class AsyncRequester(Protocol):
    """A protocol for a class that sends asynchronous requests."""

    async def get(self, request: Request) -> Any: ...

    async def get_model(self, request: Request, model: type[T]) -> T: ...


class SyncResource:
    """The base class of the synchronous resources."""

    def __init__(self, requester: SyncRequester) -> None:
        assert hasattr(requester, 'get_model')

        self._requester = requester

    def _get(self, request: Request) -> Any:
        assert isinstance(request, Request)

        return self._requester.get(request)

    def _get_model(self, request: Request, model: type[T]) -> T:
        assert isinstance(request, Request)
        assert model is not None

        return self._requester.get_model(request, model)


class AsyncResource:
    """The base class of the asynchronous resources."""

    def __init__(self, requester: AsyncRequester) -> None:
        assert hasattr(requester, 'get_model')

        self._requester = requester

    async def _get(self, request: Request) -> Any:
        assert isinstance(request, Request)

        return await self._requester.get(request)

    async def _get_model(self, request: Request, model: type[T]) -> T:
        assert isinstance(request, Request)
        assert model is not None

        return await self._requester.get_model(request, model)
