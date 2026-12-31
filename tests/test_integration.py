from __future__ import annotations

from operator import attrgetter, methodcaller

import pytest

from typing_extensions import Any, Callable

from tests.support import (
    VALID_EMPTY,
    VALID_LIST,
    VALID_PLAYER_LANDING,
    VALID_RESULT_SET,
    VALID_ROSTER,
    VALID_STANDINGS,
    Recorder,
    async_nhl,
    sync_nhl,
)

from slapshot.enums import Milestone


WEB = 'https://api-web.nhle.com/v1'
RECORDS = 'https://records.nhl.com/site/api'
STATS = 'https://api.nhle.com/stats/rest'
SEARCH = 'https://search.d3.nhle.com/api/v1'

GAME = 2023020001
PLAYER = 8478402

draft = attrgetter('draft')
games = attrgetter('games')
players = attrgetter('players')
records = attrgetter('records')
schedule = attrgetter('schedule')
standings = attrgetter('standings')
stats = attrgetter('stats')
teams = attrgetter('teams')

CLEAN_CASES = (
    (VALID_EMPTY, draft, methodcaller('picks'), f'{WEB}/draft/picks/now'),
    (VALID_EMPTY, draft, methodcaller('picks', 2023, draft_round=2), f'{WEB}/draft/picks/2023/2'),
    (VALID_EMPTY, draft, methodcaller('rankings'), f'{WEB}/draft/rankings/now'),
    (
        VALID_EMPTY,
        draft,
        methodcaller('rankings', 2023, category=2),
        f'{WEB}/draft/rankings/2023/2',
    ),
    (VALID_EMPTY, games, methodcaller('boxscore', GAME), f'{WEB}/gamecenter/{GAME}/boxscore'),
    (VALID_EMPTY, games, methodcaller('landing', GAME), f'{WEB}/gamecenter/{GAME}/landing'),
    (
        VALID_EMPTY,
        games,
        methodcaller('play_by_play', GAME),
        f'{WEB}/gamecenter/{GAME}/play-by-play',
    ),
    (VALID_EMPTY, games, methodcaller('right_rail', GAME), f'{WEB}/gamecenter/{GAME}/right-rail'),
    (VALID_EMPTY, games, methodcaller('story', GAME), f'{WEB}/wsc/game-story/{GAME}'),
    (VALID_EMPTY, games, methodcaller('scoreboard'), f'{WEB}/scoreboard/now'),
    (VALID_EMPTY, games, methodcaller('scores'), f'{WEB}/score/now'),
    (VALID_EMPTY, games, methodcaller('scores', '2025-01-01'), f'{WEB}/score/2025-01-01'),
    (VALID_EMPTY, players, methodcaller('game_log', PLAYER), f'{WEB}/player/{PLAYER}/game-log/now'),
    (
        VALID_PLAYER_LANDING,
        players,
        methodcaller('landing', PLAYER),
        f'{WEB}/player/{PLAYER}/landing',
    ),
    (VALID_EMPTY, players, methodcaller('spotlight'), f'{WEB}/player-spotlight'),
    (
        VALID_RESULT_SET,
        records,
        methodcaller('all_time_record'),
        f'{RECORDS}/all-time-record-vs-franchise',
    ),
    (VALID_RESULT_SET, records, methodcaller('attendance'), f'{RECORDS}/attendance'),
    (VALID_RESULT_SET, records, methodcaller('draft'), f'{RECORDS}/draft'),
    (VALID_RESULT_SET, records, methodcaller('franchise_details'), f'{RECORDS}/franchise-detail'),
    (
        VALID_RESULT_SET,
        records,
        methodcaller('franchise_goalie_records'),
        f'{RECORDS}/franchise-goalie-records',
    ),
    (
        VALID_RESULT_SET,
        records,
        methodcaller('franchise_season_records'),
        f'{RECORDS}/franchise-season-records',
    ),
    (
        VALID_RESULT_SET,
        records,
        methodcaller('franchise_season_results'),
        f'{RECORDS}/franchise-season-results',
    ),
    (
        VALID_RESULT_SET,
        records,
        methodcaller('franchise_skater_records'),
        f'{RECORDS}/franchise-skater-records',
    ),
    (
        VALID_RESULT_SET,
        records,
        methodcaller('franchise_team_totals'),
        f'{RECORDS}/franchise-team-totals',
    ),
    (VALID_RESULT_SET, records, methodcaller('franchises'), f'{RECORDS}/franchise'),
    (
        VALID_RESULT_SET,
        records,
        methodcaller('milestone', Milestone.GOAL_SEASON_50),
        f'{RECORDS}/milestone-50-goal-season',
    ),
    (VALID_RESULT_SET, records, methodcaller('officials'), f'{RECORDS}/officials'),
    (VALID_RESULT_SET, records, methodcaller('players'), f'{RECORDS}/player'),
    (VALID_RESULT_SET, records, methodcaller('playoff_series'), f'{RECORDS}/playoff-series'),
    (VALID_RESULT_SET, records, methodcaller('trophies'), f'{RECORDS}/trophy'),
    (VALID_EMPTY, schedule, methodcaller('by_date', '2025-01-01'), f'{WEB}/schedule/2025-01-01'),
    (
        VALID_EMPTY,
        schedule,
        methodcaller('club_month', 'TOR'),
        f'{WEB}/club-schedule/TOR/month/now',
    ),
    (
        VALID_EMPTY,
        schedule,
        methodcaller('club_season', 'TOR', 20242025),
        f'{WEB}/club-schedule-season/TOR/20242025',
    ),
    (VALID_EMPTY, schedule, methodcaller('club_week', 'TOR'), f'{WEB}/club-schedule/TOR/week/now'),
    (VALID_EMPTY, schedule, methodcaller('now'), f'{WEB}/schedule/now'),
    (
        VALID_STANDINGS,
        standings,
        methodcaller('by_date', '2025-01-01'),
        f'{WEB}/standings/2025-01-01',
    ),
    (VALID_STANDINGS, standings, methodcaller('now'), f'{WEB}/standings/now'),
    (VALID_EMPTY, standings, methodcaller('seasons'), f'{WEB}/standings-season'),
    (
        VALID_EMPTY,
        teams,
        methodcaller('club_stats', 'TOR', season=20242025),
        f'{WEB}/club-stats/TOR/20242025/2',
    ),
    (VALID_EMPTY, teams, methodcaller('club_stats', 'TOR'), f'{WEB}/club-stats/TOR/now'),
    (VALID_EMPTY, teams, methodcaller('club_stats_seasons', 'TOR'), f'{WEB}/club-stats-season/TOR'),
    (VALID_EMPTY, teams, methodcaller('prospects', 'TOR'), f'{WEB}/prospects/TOR'),
    (
        VALID_ROSTER,
        teams,
        methodcaller('roster', 'TOR', season=20242025),
        f'{WEB}/roster/TOR/20242025',
    ),
    (VALID_ROSTER, teams, methodcaller('roster', 'TOR'), f'{WEB}/roster/TOR/current'),
    (VALID_EMPTY, teams, methodcaller('roster_seasons', 'TOR'), f'{WEB}/roster-season/TOR'),
    (VALID_EMPTY, stats, methodcaller('config'), f'{STATS}/en/config'),
    (VALID_RESULT_SET, stats, methodcaller('franchises'), f'{STATS}/en/franchise'),
    (VALID_RESULT_SET, stats, methodcaller('glossary'), f'{STATS}/en/glossary'),
    (VALID_RESULT_SET, stats, methodcaller('seasons'), f'{STATS}/en/season'),
)

PARAM_CASES = (
    (VALID_EMPTY, players, methodcaller('goalie_leaders'), '/v1/goalie-stats-leaders/current'),
    (VALID_EMPTY, players, methodcaller('skater_leaders'), '/v1/skater-stats-leaders/current'),
    (VALID_LIST, players, methodcaller('search', 'mcdavid'), '/api/v1/search/player'),
    (VALID_RESULT_SET, stats, methodcaller('skaters'), '/stats/rest/en/skater/summary'),
    (VALID_RESULT_SET, stats, methodcaller('goalies'), '/stats/rest/en/goalie/summary'),
    (VALID_RESULT_SET, stats, methodcaller('teams'), '/stats/rest/en/team/summary'),
    (
        VALID_RESULT_SET,
        stats,
        methodcaller('report', 'skater', 'summary'),
        '/stats/rest/en/skater/summary',
    ),
)


@pytest.mark.parametrize(('payload', 'resource', 'call', 'expected'), CLEAN_CASES)
def test_sync_final_url(
    payload: bytes,
    resource: Callable[[Any], Any],
    call: Callable[[Any], Any],
    expected: str,
) -> None:
    assert payload.startswith((b'{', b'['))

    recorder = Recorder(payload)
    call(resource(sync_nhl(recorder)))
    assert recorder.url == expected


@pytest.mark.parametrize(('payload', 'resource', 'call', 'expected'), CLEAN_CASES)
async def test_async_final_url(
    payload: bytes,
    resource: Callable[[Any], Any],
    call: Callable[[Any], Any],
    expected: str,
) -> None:
    assert payload.startswith((b'{', b'['))

    recorder = Recorder(payload)
    await call(resource(async_nhl(recorder)))
    assert recorder.url == expected


@pytest.mark.parametrize(('payload', 'resource', 'call', 'expected'), PARAM_CASES)
def test_sync_final_path(
    payload: bytes,
    resource: Callable[[Any], Any],
    call: Callable[[Any], Any],
    expected: str,
) -> None:
    assert payload.startswith((b'{', b'['))

    recorder = Recorder(payload)
    call(resource(sync_nhl(recorder)))
    assert recorder.path == expected


@pytest.mark.parametrize(('payload', 'resource', 'call', 'expected'), PARAM_CASES)
async def test_async_final_path(
    payload: bytes,
    resource: Callable[[Any], Any],
    call: Callable[[Any], Any],
    expected: str,
) -> None:
    assert payload.startswith((b'{', b'['))

    recorder = Recorder(payload)
    await call(resource(async_nhl(recorder)))
    assert recorder.path == expected
