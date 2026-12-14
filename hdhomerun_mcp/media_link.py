"""The shared media-item link key the recorded files read carries (SCION-SOURCE-INGEST-R926.15).

The ``media-library-link`` contract keys a media item by the SHA-256 of
``kind|title|year``. This module only assembles that raw string from a recorded
file; the contract's own normalizer folds the title and mints the key, so no key
rule is repeated here. Only a recorded movie takes a key: its original air date
is the work's release date, whereas a recorded episode names no year of its series.
"""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

#: The recorded-file field the declared recordings source reads the key from.
LINK_KEY_FIELD = "MediaLinkKey"

_MOVIE_CATEGORY = "movies"


def _air_year(value: Any) -> str | None:
    if isinstance(value, bool) or not isinstance(value, int | float):
        return None
    try:
        return str(datetime.fromtimestamp(value, UTC).year)
    except (OverflowError, OSError, ValueError):
        return None


def media_link_key(recording: dict[str, Any]) -> str | None:
    """``movie|title|year`` for a recorded movie that names a title and an air date, else ``None``."""
    category = str(recording.get("Category") or "").strip().lower()
    title = str(recording.get("Title") or "").strip()
    year = _air_year(recording.get("OriginalAirdate"))
    if category != _MOVIE_CATEGORY or not title or year is None:
        return None
    return f"movie|{title}|{year}"


def with_media_link_keys(result: Any) -> Any:
    """``result`` with the link key set on every recorded file that has one."""
    for recording in result if isinstance(result, list) else ():
        if isinstance(recording, dict):
            key = media_link_key(recording)
            if key is not None:
                recording[LINK_KEY_FIELD] = key
    return result
