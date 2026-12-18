"""Parse human-readable duration strings into seconds."""

import re

_VALID_PATTERN = re.compile(r"^[ \t\r\n]*(?:[0-9]+[dhmsDHMS][ \t\r\n]*)+$")
_COMPONENT_PATTERN = re.compile(r"([0-9]+)([dhmsDHMS])")

_UNIT_MULTIPLIERS = {
    "d": 86400,
    "h": 3600,
    "m": 60,
    "s": 1,
}


def parse_duration(text: str) -> int:
    """Convert a duration string (e.g. '1h30m', '45s') into total seconds."""
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, got {type(text).__name__}")

    if not _VALID_PATTERN.fullmatch(text):
        raise ValueError(f"Invalid duration string: {text!r}")

    total = 0
    for match in _COMPONENT_PATTERN.finditer(text):
        value = int(match.group(1))
        unit = match.group(2).lower()
        total += value * _UNIT_MULTIPLIERS[unit]

    return total
