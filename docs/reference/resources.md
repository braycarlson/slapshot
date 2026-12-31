# Resources

This page lists the methods of each resource. A resource is an attribute of the client:

```python
from slapshot import NHL

with NHL() as client:
    standings = client.standings.now()
    player = client.players.landing(8478402)
```

The methods of `AsyncNHL` have the same names and arguments. Use `await` to call them.

## Arguments

These arguments are used by more than one method:

| Argument | Description | Example |
|---|---|---|
| `date` | A date in the format `YYYY-MM-DD`. | `'2025-01-15'` |
| `franchise`, `game`, `player` | The ID of a franchise, game or player. | `8478402` |
| `game_type` | A [`GameType`](enums.md#gametype) or its number. | `GameType.PLAYOFF` or `3` |
| `month` | A month in the format `YYYY-MM`. | `'2025-01'` |
| `season` | The two years of a season. The first season is `19171918`. | `20252026` |
| `team` | A [`Team`](enums.md#team) or its abbreviation. | `Team.EDMONTON` or `'EDM'` |

If an optional `season`, `date`, `month` or `year` is omitted, the current data is returned. The `stats` and `records` methods return the data of all seasons instead.

The arguments are validated before the request is sent. An invalid value raises a subclass of [`InvalidParameterError`](errors.md#parameter-errors).

## Standings

| Method | Description | Return Type |
|---|---|---|
| `now()` | The current standings. | [`StandingsResponse`](models.md#standingsresponse) |
| `by_date(date)` | The standings on a date. | [`StandingsResponse`](models.md#standingsresponse) |
| `seasons()` | The seasons that have standings. | `dict` |

```python
standings = client.standings.now()

for team in standings.standings:
    print(team.team_name.default, team.points)
```

## Schedule

| Method | Description | Return Type |
|---|---|---|
| `now()` | The schedule of the league for the current week. | `dict` |
| `by_date(date)` | The schedule of the league for the week that begins on a date. | `dict` |
| `club_week(team, *, date=None)` | The schedule of a team for the week that begins on a date. | `dict` |
| `club_month(team, *, month=None)` | The schedule of a team for a month. | `dict` |
| `club_season(team, season)` | The schedule of a team for a season. | `dict` |

```python
from slapshot import Team

schedule = client.schedule.club_week(Team.EDMONTON, date='2025-01-15')

for game in schedule['games']:
    print(game['gameDate'])
```

## Games

| Method | Description | Return Type |
|---|---|---|
| `landing(game)` | The summary of a game. | `dict` |
| `boxscore(game)` | The boxscore of a game. | `dict` |
| `play_by_play(game)` | The plays of a game. | `dict` |
| `right_rail(game)` | The linescore, team statistics and season series of a game. | `dict` |
| `story(game)` | The story of a game. | `dict` |
| `scores(date=None)` | The scores of the games on a date. | `dict` |
| `scoreboard()` | The current scoreboard. | `dict` |

```python
game = client.games.play_by_play(2024020500)
print(len(game['plays']))
```

## Players

| Method | Description | Return Type |
|---|---|---|
| `landing(player)` | The profile of a player. | [`PlayerLanding`](models.md#playerlanding) |
| `game_log(player, *, season=None, game_type=GameType.REGULAR)` | The statistics of a player for each game of a season. | `dict` |
| `search(query, *, limit=20, active=None, culture='en-us')` | The players whose name matches the query. | [`list[PlayerSearchResult]`](models.md#playersearchresult) |
| `skater_leaders(*, season=None, game_type=GameType.REGULAR, categories=None, limit=5)` | The skaters who lead each category. | `dict` |
| `goalie_leaders(*, season=None, game_type=GameType.REGULAR, categories=None, limit=5)` | The goalies who lead each category. | `dict` |
| `spotlight()` | The players that are featured by the NHL. | `list` |

`game_type` is ignored if `season` is omitted. The `categories` argument is a string with one or more categories, such as `'goals,assists'`. To limit a search to active or inactive players, use `active=True` or `active=False`.

```python
players = client.players.search('mcdavid', limit=3)
print([player.name for player in players])
```

## Teams

| Method | Description | Return Type |
|---|---|---|
| `roster(team, *, season=None)` | The roster of a team. | [`Roster`](models.md#roster) |
| `roster_seasons(team)` | The seasons that have a roster. | `list` |
| `prospects(team)` | The prospects of a team. | `dict` |
| `club_stats(team, *, season=None, game_type=GameType.REGULAR)` | The statistics of the players on a team. | `dict` |
| `club_stats_seasons(team)` | The seasons that have statistics. | `list` |

```python
from slapshot import Team

roster = client.teams.roster(Team.EDMONTON)
print(len(roster.forwards), len(roster.defensemen), len(roster.goalies))
```

## Draft

| Method | Description | Return Type |
|---|---|---|
| `picks(year=None, *, draft_round=1)` | The picks of a draft. | `dict` |
| `rankings(year=None, *, category=1)` | The rankings of the prospects for a draft. | `dict` |

The `draft_round` argument is a number or `'all'`. The `category` argument is one of these numbers:

| Category | Description |
|---|---|
| `1` | North American skaters. |
| `2` | International skaters. |
| `3` | North American goalies. |
| `4` | International goalies. |

```python
draft = client.draft.picks(2015)
print(draft['picks'][0]['lastName']['default'])
```

## Stats

| Method | Description | Return Type |
|---|---|---|
| `skaters(report='summary', *, ...)` | A report about skaters, sorted by points. | [`ResultSet`](models.md#resultset) |
| `goalies(report='summary', *, ...)` | A report about goalies, sorted by wins. | [`ResultSet`](models.md#resultset) |
| `teams(report='summary', *, ...)` | A report about teams, sorted by points. | [`ResultSet`](models.md#resultset) |
| `report(subject, report, *, ...)` | A report about a subject, such as `'skater'`, `'goalie'` or `'team'`. | [`ResultSet`](models.md#resultset) |
| `franchises(language=Language.ENGLISH)` | The franchises of the league. | [`ResultSet`](models.md#resultset) |
| `seasons(language=Language.ENGLISH)` | The seasons of the league. | [`ResultSet`](models.md#resultset) |
| `glossary(language=Language.ENGLISH)` | The definitions of the statistics. | [`ResultSet`](models.md#resultset) |
| `config(language=Language.ENGLISH)` | The columns of each report. | `dict` |

The first four methods accept these keyword arguments:

| Argument | Description | Default |
|---|---|---|
| `season` | The season of the statistics. | `None` |
| `game_type` | The type of game. | `None` |
| `sort` | The name of a property, or a sequence of dictionaries with a `property` and a `direction`. | `None` |
| `limit` | The maximum number of rows. | `50` |
| `start` | The index of the first row. | `0` |
| `aggregate` | Whether the seasons of a player or team are combined into one row. | `False` |
| `game` | Whether there is a row for each game. | `False` |
| `cayenne` | A dictionary of additional filters, or a cayenne expression that replaces all of the filters. | `None` |
| `language` | The [`Language`](enums.md#language) of the response. | `Language.ENGLISH` |

```python
from slapshot import GameType, SortDirection

skaters = client.stats.report(
    'skater',
    'summary',
    season=20252026,
    game_type=GameType.REGULAR,
    sort=({'property': 'goals', 'direction': SortDirection.DESCENDING},),
    limit=3
)

for row in skaters.data:
    print(row['skaterFullName'], row['goals'])
```

## Records

All of the methods return a [`ResultSet`](models.md#resultset). The `team` argument of these methods is the ID of a team, such as `22`.

| Method | Description |
|---|---|
| `all_time_record(franchise=None, game_type=None)` | The record of a franchise against each opponent. |
| `attendance()` | The attendance of each season. |
| `draft(*, team=None, year=None)` | The draft picks of a team or year. |
| `franchise_details(*, ...)` | The details of each franchise, such as the coaches and captains. |
| `franchise_goalie_records(*, ...)` | The records of the goalies of each franchise. |
| `franchise_season_records(*, ...)` | The records of each franchise for a single season. |
| `franchise_season_results(*, ...)` | The results of each franchise for each season. |
| `franchise_skater_records(*, ...)` | The records of the skaters of each franchise. |
| `franchise_team_totals(*, ...)` | The totals of each franchise for all seasons. |
| `franchises(*, ...)` | The franchises of the league. |
| `milestone(name)` | The players who have reached a [`Milestone`](enums.md#milestone). |
| `officials(active=None)` | The officials of the league. |
| `players(team=None)` | The players of a team, or all players. |
| `playoff_series(*, series=None, season=None)` | The playoff series with a title or in a season. |
| `trophies()` | The trophies of the league. |

The `franchises` and `franchise_*` methods accept these keyword arguments:

| Argument | Description |
|---|---|
| `franchise` | The ID of the franchise. |
| `team` | The ID of the most recent team of the franchise. |
| `season` | The season of the records. |
| `sort` | The name of the property to sort by. |
| `order` | A [`SortDirection`](enums.md#sortdirection), or `'ASC'` or `'DESC'`. |

```python
from slapshot import Milestone

milestone = client.records.milestone(Milestone.GOAL_CAREER_500)
print(milestone.total)
```
