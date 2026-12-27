"""YouTube Data API trend-signal collector.

This module gathers recent, high-view educational videos as research signals.
It does not claim to measure all YouTube trends or infer private search volume.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
import os
from typing import Any

import requests

YOUTUBE_API_BASE = "https://www.googleapis.com/youtube/v3"


class TrendResearchError(RuntimeError):
    """Raised when trend research cannot be completed safely."""


def collect_trend_signals(
    subjects: list[str],
    *,
    api_key: str | None = None,
    lookback_days: int = 7,
    per_subject: int = 10,
    region_code: str = "IN",
    language: str = "hi",
    session: Any = requests,
    now: datetime | None = None,
) -> list[dict[str, Any]]:
    """Collect recent popular-video signals for each configured subject."""
    key = api_key or os.getenv("YOUTUBE_API_KEY")
    if not key:
        raise TrendResearchError("YOUTUBE_API_KEY is not set")

    if lookback_days < 1 or per_subject < 1 or per_subject > 50:
        raise ValueError("lookback_days must be positive and per_subject must be 1..50")

    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    published_after = (current - timedelta(days=lookback_days)).isoformat().replace("+00:00", "Z")

    signals: list[dict[str, Any]] = []
    for subject in subjects:
        response = session.get(
            f"{YOUTUBE_API_BASE}/search",
            params={
                "part": "snippet",
                "type": "video",
                "q": f"{subject} education",
                "order": "viewCount",
                "publishedAfter": published_after,
                "maxResults": per_subject,
                "regionCode": region_code,
                "relevanceLanguage": language,
                "key": key,
            },
            timeout=20,
        )
        if response.status_code != 200:
            raise TrendResearchError(
                f"YouTube search failed for {subject!r}: HTTP {response.status_code}"
            )
        payload = response.json()
        for item in payload.get("items", []):
            video_id = item.get("id", {}).get("videoId")
            snippet = item.get("snippet", {})
            if not video_id:
                continue
            signals.append({
                "subject": subject,
                "video_id": video_id,
                "title": snippet.get("title", ""),
                "channel_title": snippet.get("channelTitle", ""),
                "published_at": snippet.get("publishedAt", ""),
                "source_url": f"https://www.youtube.com/watch?v={video_id}",
                "signal_type": "recent_high_view_count_search_result",
            })

    # A video can appear for more than one subject query; keep the first match.
    unique: dict[str, dict[str, Any]] = {}
    for signal in signals:
        unique.setdefault(signal["video_id"], signal)
    return list(unique.values())
