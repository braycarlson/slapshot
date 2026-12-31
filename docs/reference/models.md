# Models

This page lists the models that are returned by the client. A model is a [`msgspec`](https://jcristharif.com/msgspec/) struct:

```python
from slapshot import NHL

with NHL() as client:
    player = client.players.landing(8478402)
    print(player.first_name.default, player.position, player.sweater_number)
```

The names of the attributes are in snake case. For example, the `sweaterNumber` field of the API is `sweater_number`. If the API returns a field that is not in the model, the field is ignored.

| Method | Model |
|---|---|
| `players.landing` | `PlayerLanding` |
| `players.search` | `list[PlayerSearchResult]` |
| `standings.now` and `standings.by_date` | `StandingsResponse` |
| `stats.*`, except for `stats.config` | `ResultSet` |
| `records.*` | `ResultSet` |
| `teams.roster` | `Roster` |

You can import the models from `slapshot`.

## LocalizedName

| Attribute | Type | Description |
|---|---|---|
| `default` | `str` | The name in English. |
| `cs`, `de`, `es`, `fi`, `fr`, `sk`, `sv` | `str \| None` | The name in another language. |

## PlayerLanding

| Attribute | Type | Description |
|---|---|---|
| `player_id` | `int` | The ID of the player. |
| `is_active` | `bool` | Whether the player is active. |
| `first_name`, `last_name` | `LocalizedName` | The name of the player. |
| `position` | `str \| None` | The position of the player. |
| `sweater_number` | `int \| None` | The number of the player. |
| `current_team_abbrev` | `str \| None` | The abbreviation of the current team. |
| `current_team_id` | `int \| None` | The ID of the current team. |
| `birth_date`, `birth_country` | `str \| None` | The date and country of birth. |
| `headshot`, `hero_image` | `str \| None` | The URLs of the images. |
| `draft_details`, `career_totals`, `featured_stats` | `dict \| None` | The decoded JSON. |
| `awards`, `last_5_games`, `season_totals` | `list[dict] \| None` | The decoded JSON. |

## PlayerSearchResult

| Attribute | Type | Description |
|---|---|---|
| `player_id` | `str` | The ID of the player. |
| `name` | `str` | The name of the player. |
| `active` | `bool \| None` | Whether the player is active. |
| `position_code` | `str \| None` | The position of the player. |
| `sweater_number` | `int \| None` | The number of the player. |
| `team_abbrev` | `str \| None` | The abbreviation of the current team. |
| `team_id` | `str \| int \| None` | The ID of the current team. |
| `last_team_abbrev` | `str \| None` | The abbreviation of the last team. |
| `last_team_id`, `last_season_id` | `str \| int \| None` | The IDs of the last team and season. |
| `height` | `str \| None` | The height in feet and inches. |
| `height_in_inches`, `height_in_centimeters` | `int \| None` | The height. |
| `weight_in_pounds`, `weight_in_kilograms` | `int \| None` | The weight. |
| `birth_city`, `birth_state_province`, `birth_country` | `str \| None` | The place of birth. |

## ResultSet

| Attribute | Type | Description |
|---|---|---|
| `data` | `list[dict]` | The rows. The keys are in camel case, such as `fullName`. |
| `total` | `int` | The number of rows that are available. |

```python
franchises = client.stats.franchises()

for row in franchises.data:
    print(row['fullName'])
```

## Roster

| Attribute | Type | Description |
|---|---|---|
| `forwards` | `list[RosterPlayer]` | The forwards. |
| `defensemen` | `list[RosterPlayer]` | The defensemen. |
| `goalies` | `list[RosterPlayer]` | The goalies. |

```python
from slapshot import Team

roster = client.teams.roster(Team.EDMONTON)

for player in roster.forwards:
    print(player.sweater_number, player.last_name.default)
```

## RosterPlayer

| Attribute | Type | Description |
|---|---|---|
| `id` | `int` | The ID of the player. |
| `first_name`, `last_name` | `LocalizedName \| None` | The name of the player. |
| `position_code` | `str \| None` | The position: `C`, `L`, `R`, `D` or `G`. |
| `sweater_number` | `int \| None` | The number of the player. |
| `shoots_catches` | `str \| None` | The hand that the player shoots or catches with: `L` or `R`. |
| `birth_date`, `birth_country` | `str \| None` | The date and country of birth. |
| `birth_city`, `birth_state_province` | `LocalizedName \| None` | The place of birth. |
| `height_in_inches`, `height_in_centimeters` | `int \| None` | The height. |
| `weight_in_pounds`, `weight_in_kilograms` | `int \| None` | The weight. |
| `headshot` | `str \| None` | The URL of the image. |

## StandingsResponse

| Attribute | Type | Description |
|---|---|---|
| `standings` | `list[StandingsTeam]` | The teams. |
| `standings_date_time_utc` | `str \| None` | The time of the standings. |
| `wild_card_indicator` | `bool \| None` | Whether the standings include the wild card. |

## StandingsTeam

| Attribute | Type | Description |
|---|---|---|
| `team_name`, `team_abbrev` | `LocalizedName` | The name and abbreviation of the team. |
| `points`, `games_played` | `int \| None` | The points and games played. |
| `wins`, `losses`, `ot_losses`, `ties` | `int \| None` | The record of the team. |
| `goal_for`, `goal_against`, `goal_differential` | `int \| None` | The goals of the team. |
| `streak_code` | `str \| None` | The type of the current streak, such as `W`. |
| `streak_count` | `int \| None` | The number of games in the current streak. |
| `conference_name`, `division_name` | `str \| None` | The conference and division. |
| `league_sequence`, `conference_sequence`, `division_sequence`, `wildcard_sequence` | `int \| None` | The position in the standings. |

The statistics are also available for home games, road games and the last ten games, such as `home_wins`, `road_wins` and `l10_wins`.
