# Client

This page describes how to create and configure a client. `NHL` is the synchronous client, and `AsyncNHL` is the asynchronous client:

```python
from slapshot import NHL

with NHL(timeout=10.0) as client:
    standings = client.standings.now()
```

The connections are closed at the end of the `with` block. Both clients accept the same arguments:

| Argument | Description | Default |
|---|---|---|
| `timeout` | The timeout of a request in seconds. It must be greater than zero. | `30.0` |
| `client` | An `httpx.Client` for `NHL`, or an `httpx.AsyncClient` for `AsyncNHL`. | `None` |
| `warn_unknown_fields` | Whether an `UnknownFieldWarning` is issued when a response contains a field that is not in its model. | `False` |

If you do not use a `with` block, call `close`:

```python
client = NHL()

try:
    standings = client.standings.now()
finally:
    client.close()
```

For `AsyncNHL`, use `async with` or `await client.close()`.

## Custom Client

To use a proxy, retries or your own headers, create an `httpx` client and pass it to slapshot:

```python
import httpx

from slapshot import NHL

transport = httpx.HTTPTransport(retries=3)

with httpx.Client(follow_redirects=True, timeout=10.0, transport=transport) as http_client:
    client = NHL(client=http_client)
    standings = client.standings.now()
```

Set the timeout in the `httpx` client, because the `timeout` argument is not used in this case. slapshot does not close a client that you have created.

## Attributes

| Attribute | Class | Asynchronous Class | Service |
|---|---|---|---|
| `client.draft` | `Draft` | `AsyncDraft` | Web |
| `client.games` | `Games` | `AsyncGames` | Web |
| `client.players` | `Players` | `AsyncPlayers` | Web and Search |
| `client.records` | `Records` | `AsyncRecords` | Records |
| `client.schedule` | `Schedule` | `AsyncSchedule` | Web |
| `client.standings` | `Standings` | `AsyncStandings` | Web |
| `client.stats` | `Stats` | `AsyncStats` | Stats |
| `client.teams` | `Teams` | `AsyncTeams` | Web |

See [Resources](resources.md) for the methods of each class.

## Methods

| Method | Description |
|---|---|
| `get(request)` | A method that sends a request and returns the decoded JSON. |
| `get_model(request, model)` | A method that sends a request and decodes the response into a model. |

See [Raw Requests](raw_requests.md) for how to create a request.
