# slapshot

slapshot is a synchronous and asynchronous client for the unofficial NHL API. This example prints the points of each team in the league:

```python
from slapshot import NHL

with NHL() as client:
    standings = client.standings.now()

    for team in standings.standings:
        print(team.team_name.default, team.points)
```

## Services

The API consists of four services. The endpoints are grouped into attributes of the client:

| Service | URL | Attributes |
|---|---|---|
| Web | `https://api-web.nhle.com/v1` | `standings`, `schedule`, `games`, `players`, `teams` and `draft` |
| Stats | `https://api.nhle.com/stats/rest` | `stats` |
| Records | `https://records.nhl.com/site/api` | `records` |
| Search | `https://search.d3.nhle.com/api/v1` | `players.search` |

The API is not documented by the NHL, and an endpoint can change without notice.

## Setup

- [Installation](setup/installation.md)
- [Quickstart](setup/quickstart.md)

## Reference

- [Client](reference/client.md)
- [Resources](reference/resources.md)
- [Models](reference/models.md)
- [Enums](reference/enums.md)
- [Errors](reference/errors.md)
- [Raw Requests](reference/raw_requests.md)
