from __future__ import annotations

from enum import IntEnum, StrEnum


class GameType(IntEnum):
    """An enumeration of the game types."""

    PRESEASON = 1
    REGULAR = 2
    PLAYOFF = 3


class Language(StrEnum):
    """An enumeration of the languages that the stats API supports."""

    ENGLISH = 'en'
    FRENCH = 'fr'


class Milestone(StrEnum):
    """An enumeration of the milestones in the records API."""

    GOAL_CAREER_500 = '500-goal-career'
    GOAL_GAME_5 = '5-goal-game'
    GOAL_SEASON_50 = '50-goal-season'
    POINT_CAREER_1000 = '1000-point-career'
    POINT_SEASON_100 = '100-point-season'


class SortDirection(StrEnum):
    """An enumeration of the sort directions."""

    ASCENDING = 'ASC'
    DESCENDING = 'DESC'


class Team(StrEnum):
    """An enumeration of the team abbreviations."""

    ANAHEIM = 'ANA'
    BOSTON = 'BOS'
    BUFFALO = 'BUF'
    CALGARY = 'CGY'
    CAROLINA = 'CAR'
    CHICAGO = 'CHI'
    COLORADO = 'COL'
    COLUMBUS = 'CBJ'
    DALLAS = 'DAL'
    DETROIT = 'DET'
    EDMONTON = 'EDM'
    FLORIDA = 'FLA'
    LOS_ANGELES = 'LAK'
    MINNESOTA = 'MIN'
    MONTREAL = 'MTL'
    NASHVILLE = 'NSH'
    NEW_JERSEY = 'NJD'
    NY_ISLANDERS = 'NYI'
    NY_RANGERS = 'NYR'
    OTTAWA = 'OTT'
    PHILADELPHIA = 'PHI'
    PITTSBURGH = 'PIT'
    SAN_JOSE = 'SJS'
    SEATTLE = 'SEA'
    ST_LOUIS = 'STL'
    TAMPA_BAY = 'TBL'
    TORONTO = 'TOR'
    UTAH = 'UTA'
    VANCOUVER = 'VAN'
    VEGAS = 'VGK'
    WASHINGTON = 'WSH'
    WINNIPEG = 'WPG'
