from __future__ import annotations

from types import MappingProxyType

from typing_extensions import Any, TYPE_CHECKING

if TYPE_CHECKING:
    import httpx


BODY_PREVIEW_LENGTH_MAX = 200
SEASON_YEAR_START_MIN = 1917


class NHLError(Exception):
    """The base class of the exceptions that slapshot raises."""

    def __reduce__(self) -> tuple[Any, ...]:
        return type(self).__new__, (type(self), *self.args), self.__dict__


class NHLConnectionError(NHLError):
    """An exception that is raised when the connection to the API fails."""


class NHLTimeoutError(NHLConnectionError):
    """An exception that is raised when a request times out."""


class InvalidParameterError(NHLError, ValueError):
    """The base class of the exceptions that are raised for an invalid argument."""


class InvalidSeasonError(InvalidParameterError):
    """An exception that is raised when a season is not two consecutive years."""

    def __init__(self, season: int) -> None:
        if season // 10000 >= SEASON_YEAR_START_MIN:
            assert season % 10000 != season // 10000 + 1

        self.season = season
        super().__init__(
            f'season must be two consecutive years YYYYYYYY '
            f'starting at {SEASON_YEAR_START_MIN}: {season}'
        )


class InvalidDateError(InvalidParameterError):
    """An exception that is raised when a date does not have the format YYYY-MM-DD."""

    def __init__(self, date: str) -> None:
        assert isinstance(date, str)

        self.date = date
        super().__init__(f'date must be ISO format YYYY-MM-DD: {date!r}')


class InvalidMonthError(InvalidParameterError):
    """An exception that is raised when a month does not have the format YYYY-MM."""

    def __init__(self, month: str) -> None:
        assert isinstance(month, str)

        self.month = month
        super().__init__(f'month must be YYYY-MM with a month of 01 through 12: {month!r}')


class InvalidIdentifierError(InvalidParameterError):
    """An exception that is raised when an ID is not a positive integer."""

    def __init__(self, value: int, name: str) -> None:
        assert value <= 0
        assert name != ''

        self.value = value
        self.name = name
        super().__init__(f'{name} must be a positive integer: {value}')


class InvalidLimitError(InvalidParameterError):
    """An exception that is raised when a limit is not a positive integer."""

    def __init__(self, limit: int) -> None:
        assert limit <= 0

        self.limit = limit
        super().__init__(f'limit must be a positive integer: {limit}')


class InvalidStartError(InvalidParameterError):
    """An exception that is raised when a start is negative."""

    def __init__(self, start: int) -> None:
        assert start < 0

        self.start = start
        super().__init__(f'start must be zero or greater: {start}')


class InvalidTimeoutError(InvalidParameterError):
    """An exception that is raised when a timeout is not greater than zero."""

    def __init__(self, timeout: float) -> None:
        assert timeout <= 0

        self.timeout = timeout
        super().__init__(f'timeout must be a positive number of seconds: {timeout}')


class InvalidCayenneValueError(InvalidParameterError):
    """An exception that is raised when a string in a cayenne expression contains a double quote."""

    def __init__(self, value: str) -> None:
        assert '"' in value

        self.value = value
        super().__init__(f'cayenne string value must not contain a double quote: {value!r}')


class InvalidQueryError(InvalidParameterError):
    """An exception that is raised when a search query is empty."""

    def __init__(self) -> None:
        super().__init__('query must not be empty')


class InvalidDraftRoundError(InvalidParameterError):
    """An exception that is raised when a draft round is less than 1."""

    def __init__(self, draft_round: int) -> None:
        assert draft_round < 1

        self.draft_round = draft_round
        super().__init__(f'draft_round must be at least 1: {draft_round}')


class ResponseDecodeError(NHLError):
    """An exception that is raised when a response cannot be decoded."""

    def __init__(self, url: str) -> None:
        assert url != ''

        self.url = url
        super().__init__(f'could not decode the response body from {url}')


class UnexpectedContentTypeError(NHLError):
    """An exception that is raised when a response is not JSON."""

    def __init__(self, content_type: str, url: str) -> None:
        assert 'application/json' not in content_type
        assert url != ''

        self.content_type = content_type
        self.url = url
        super().__init__(f'expected a JSON response but received {content_type!r} from {url}')


class APIStatusError(NHLError):
    """An exception that is raised when the status of a response is 400 or greater."""

    def __init__(self, response: httpx.Response) -> None:
        assert response.status_code >= 400

        self.response = response
        self.status_code = response.status_code
        body = response.text[:BODY_PREVIEW_LENGTH_MAX]
        super().__init__(f'{response.status_code} for {response.request.url}: {body}')


class BadRequestError(APIStatusError):
    """An exception that is raised when the status of a response is 400."""


class ForbiddenError(APIStatusError):
    """An exception that is raised when the status of a response is 403."""


class NotFoundError(APIStatusError):
    """An exception that is raised when the status of a response is 404."""


class RateLimitError(APIStatusError):
    """An exception that is raised when the status of a response is 429."""


class ServerError(APIStatusError):
    """An exception that is raised when the status of a response is 500 or greater."""


class UnauthorizedError(APIStatusError):
    """An exception that is raised when the status of a response is 401."""


_STATUS_ERRORS = MappingProxyType(
    {
        400: BadRequestError,
        401: UnauthorizedError,
        403: ForbiddenError,
        404: NotFoundError,
        429: RateLimitError,
    }
)


def error_from_response(response: httpx.Response) -> APIStatusError:
    assert response.status_code >= 400

    error_type = _STATUS_ERRORS.get(response.status_code)

    if error_type is not None:
        return error_type(response)

    if response.status_code >= 500:
        return ServerError(response)

    return APIStatusError(response)
