# Quickstart

This page describes how to send your first requests. `NHL` is the synchronous client:

```python
from slapshot import NHL, Team

with NHL() as client:
    standings = client.standings.now()
    print(standings.standings[0].team_name.default)

    player = client.players.landing(8478402)
    print(player.first_name.default, player.last_name.default)

    roster = client.teams.roster(Team.EDMONTON)
    print(len(roster.forwards))
```

This example prints the first team in the standings, the name of a player and the number of forwards on a team.

## Asynchronous Requests

`AsyncNHL` has the same methods. Use it with `async with`, and `await` each method:

```python
import asyncio

from slapshot import AsyncNHL, Team


async def main() -> None:
    async with AsyncNHL() as client:
        schedule = await client.schedule.club_week(Team.EDMONTON)
        print(len(schedule['games']))

        players = await client.players.search('mcdavid', limit=3)
        print([player.name for player in players])


asyncio.run(main())
```

## Responses

Some methods return a [model](../reference/models.md), whose attributes are in snake case, such as `team_name`. The other methods return the decoded JSON as a dictionary or a list, whose keys are in camel case, such as `clubTimezone`. See [Resources](../reference/resources.md) for the type that each method returns.

Names are localized, and the `default` attribute contains the English name.

## Examples

The [`examples/`](https://github.com/braycarlson/slapshot/tree/main/examples) directory contains a script for each resource. To run one of the scripts from a clone of the repository, use:

```
uv run python examples/standings.py
```
