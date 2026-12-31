# Errors

This page describes the exceptions that slapshot raises. All of them are subclasses of `NHLError`:

```python
from slapshot import NHL, NHLError, NotFoundError, RateLimitError

with NHL() as client:
    try:
        player = client.players.landing(8478402)
    except NotFoundError:
        print('The player does not exist')
    except RateLimitError:
        print('Too many requests were sent')
    except NHLError as error:
        print('The request failed:', error)
```

You can import the exceptions from `slapshot`. The subclasses of `InvalidParameterError` are in `slapshot.exceptions`.

## Connection Errors

| Exception | Description |
|---|---|
| `NHLConnectionError` | The connection to the API failed. |
| `NHLTimeoutError` | The request timed out. This is a subclass of `NHLConnectionError`. |

## Status Errors

These exceptions are raised when the status of the response is 400 or greater. The response is available as `response`, and its status as `status_code`.

| Exception | Status |
|---|---|
| `BadRequestError` | `400` |
| `UnauthorizedError` | `401` |
| `ForbiddenError` | `403` |
| `NotFoundError` | `404` |
| `RateLimitError` | `429` |
| `ServerError` | `500` or greater |
| `APIStatusError` | Any other status. This is the base class of the exceptions in this table. |

## Response Errors

The URL of the request is available as `url`.

| Exception | Description |
|---|---|
| `ResponseDecodeError` | The response cannot be decoded, or it does not match the model. |
| `UnexpectedContentTypeError` | The response is not JSON. The type is available as `content_type`. |

## Parameter Errors

These exceptions are raised before the request is sent. They are subclasses of `InvalidParameterError`, which is also a `ValueError`.

| Exception | Description |
|---|---|
| `InvalidCayenneValueError` | A string in a cayenne expression contains a double quote. |
| `InvalidDateError` | The date does not have the format `YYYY-MM-DD`. |
| `InvalidDraftRoundError` | The draft round is less than 1. |
| `InvalidIdentifierError` | An ID or a draft year is not a positive integer. |
| `InvalidLimitError` | The limit is not a positive integer. |
| `InvalidMonthError` | The month does not have the format `YYYY-MM`. |
| `InvalidQueryError` | The search query is empty. |
| `InvalidSeasonError` | The season is not two consecutive years, or it is before 1917. |
| `InvalidStartError` | The start is negative. |
| `InvalidTimeoutError` | The timeout is not greater than zero. |
