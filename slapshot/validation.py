from __future__ import annotations

import datetime

from slapshot.exceptions import (
    SEASON_YEAR_START_MIN,
    InvalidDateError,
    InvalidDraftRoundError,
    InvalidIdentifierError,
    InvalidLimitError,
    InvalidMonthError,
    InvalidSeasonError,
    InvalidStartError,
)


def season_validate(season: int) -> None:
    assert isinstance(season, int)

    year_start = season // 10000
    year_end = season % 10000

    if year_end != year_start + 1:
        raise InvalidSeasonError(season)

    if year_start < SEASON_YEAR_START_MIN:
        raise InvalidSeasonError(season)


def date_validate(date: str) -> None:
    if len(date) != 10:
        raise InvalidDateError(date)

    if date[4] != '-':
        raise InvalidDateError(date)

    if date[7] != '-':
        raise InvalidDateError(date)

    try:
        datetime.date.fromisoformat(date)
    except ValueError as exception:
        raise InvalidDateError(date) from exception


def month_validate(month: str) -> None:
    if len(month) != 7:
        raise InvalidMonthError(month)

    if month[4] != '-':
        raise InvalidMonthError(month)

    year_part = month[:4]
    month_part = month[5:]

    if not year_part.isdigit():
        raise InvalidMonthError(month)

    if not month_part.isdigit():
        raise InvalidMonthError(month)

    if not 1 <= int(month_part) <= 12:
        raise InvalidMonthError(month)


def identifier_validate(value: int, *, name: str) -> None:
    assert len(name) > 0

    if value <= 0:
        raise InvalidIdentifierError(value, name)


def pagination_validate(limit: int, start: int) -> None:
    if limit <= 0:
        raise InvalidLimitError(limit)

    if start < 0:
        raise InvalidStartError(start)


def draft_round_validate(draft_round: int) -> None:
    if draft_round < 1:
        raise InvalidDraftRoundError(draft_round)
