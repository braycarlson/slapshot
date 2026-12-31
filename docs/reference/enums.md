# Enums

This page lists the enumerations that you can use as arguments. The value of a member is also accepted:

```python
from slapshot import NHL, Team

with NHL() as client:
    client.teams.roster(Team.EDMONTON)
    client.teams.roster('EDM')
```

Both lines return the same roster.

## Team

| Member | Value | Member | Value |
|---|---|---|---|
| `ANAHEIM` | `ANA` | `NASHVILLE` | `NSH` |
| `BOSTON` | `BOS` | `NEW_JERSEY` | `NJD` |
| `BUFFALO` | `BUF` | `NY_ISLANDERS` | `NYI` |
| `CALGARY` | `CGY` | `NY_RANGERS` | `NYR` |
| `CAROLINA` | `CAR` | `OTTAWA` | `OTT` |
| `CHICAGO` | `CHI` | `PHILADELPHIA` | `PHI` |
| `COLORADO` | `COL` | `PITTSBURGH` | `PIT` |
| `COLUMBUS` | `CBJ` | `SAN_JOSE` | `SJS` |
| `DALLAS` | `DAL` | `SEATTLE` | `SEA` |
| `DETROIT` | `DET` | `ST_LOUIS` | `STL` |
| `EDMONTON` | `EDM` | `TAMPA_BAY` | `TBL` |
| `FLORIDA` | `FLA` | `TORONTO` | `TOR` |
| `LOS_ANGELES` | `LAK` | `UTAH` | `UTA` |
| `MINNESOTA` | `MIN` | `VANCOUVER` | `VAN` |
| `MONTREAL` | `MTL` | `VEGAS` | `VGK` |
| `WASHINGTON` | `WSH` | `WINNIPEG` | `WPG` |

## GameType

| Member | Value |
|---|---|
| `PRESEASON` | `1` |
| `REGULAR` | `2` |
| `PLAYOFF` | `3` |

## Language

This enumeration is used by the methods of `client.stats`.

| Member | Value |
|---|---|
| `ENGLISH` | `en` |
| `FRENCH` | `fr` |

## Milestone

This enumeration is used by `client.records.milestone`.

| Member | Value |
|---|---|
| `GOAL_CAREER_500` | `500-goal-career` |
| `GOAL_GAME_5` | `5-goal-game` |
| `GOAL_SEASON_50` | `50-goal-season` |
| `POINT_CAREER_1000` | `1000-point-career` |
| `POINT_SEASON_100` | `100-point-season` |

## SortDirection

This enumeration is used in the `sort` argument of a stats report and in the `order` argument of the records methods.

| Member | Value |
|---|---|
| `ASCENDING` | `ASC` |
| `DESCENDING` | `DESC` |
