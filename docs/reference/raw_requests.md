# Raw Requests

This page describes how to send a request to an endpoint that the resources do not support. A raw request can also be used to access the JSON of a response that is usually decoded into a model:

```python
from slapshot import NHL, WebEndpoint, request_build

with NHL() as client:
    url = WebEndpoint.PLAYER_LANDING.format(player=8478402)
    request = request_build(url)

    player = client.get(request)
    print(player['firstName']['default'])
```

To add query parameters, pass a dictionary to `request_build`. Parameters with a value of `None` are removed:

```python
request = request_build(WebEndpoint.SKATER_LEADERS_CURRENT, {'categories': 'goals', 'limit': 5})
```

To decode the response into a [model](models.md), use `get_model`:

```python
from slapshot import PlayerLanding

player = client.get_model(request, PlayerLanding)
print(player.first_name.default)
```

## Endpoints

The URLs of the API are defined in four enumerations:

| Enumeration | Service |
|---|---|
| `RecordsEndpoint` | Records |
| `SearchEndpoint` | Search |
| `StatsEndpoint` | Stats |
| `WebEndpoint` | Web |

## Request Functions

The modules in `slapshot.resources` contain functions that validate the arguments and return the request for a method:

```python
from slapshot import NHL
from slapshot.resources.standings import standings_by_date

with NHL() as client:
    request = standings_by_date('2025-01-15')

    standings = client.get(request)
    print(len(standings['standings']))
```

| Module | Functions |
|---|---|
| `draft` | `draft_picks` and `draft_rankings` |
| `games` | `game_boxscore`, `game_landing`, `game_play_by_play`, `game_right_rail`, `game_story`, `scoreboard_now` and `scores_by_date` |
| `players` | `goalie_leaders`, `player_game_log`, `player_landing`, `player_search`, `player_spotlight` and `skater_leaders` |
| `records` | `records_attendance`, `records_draft`, `records_franchise_report`, `records_milestone`, `records_officials`, `records_players`, `records_playoff_series`, `records_trophies` and `records_versus_franchise` |
| `schedule` | `schedule_by_date`, `schedule_club_month`, `schedule_club_season`, `schedule_club_week` and `schedule_now` |
| `standings` | `standings_by_date`, `standings_now` and `standings_seasons` |
| `stats` | `stats_config`, `stats_franchises`, `stats_glossary`, `stats_report` and `stats_seasons` |
| `teams` | `club_stats`, `club_stats_seasons`, `prospects`, `roster` and `roster_seasons` |

## Filters

The records and stats services accept a filter in the `cayenneExp` parameter. You can create it from a dictionary with `cayenne_build`:

```python
from slapshot import NHL, RecordsEndpoint, request_build
from slapshot.request import cayenne_build

with NHL() as client:
    expression = cayenne_build({'draftedByTeamId': 22, 'draftYear': 2015})
    request = request_build(RecordsEndpoint.DRAFT, {'cayenneExp': expression})

    draft = client.get(request)
    print(draft['total'])
```

| Function | Description |
|---|---|
| `cayenne_build(conditions)` | A function that creates a cayenne expression from a dictionary. Conditions with a value of `None` are removed. |
| `cayenne_build_value(value)` | A function that formats a value for a cayenne expression. |
| `sort_build(sort)` | A function that creates the `sort` parameter of a stats report. |
