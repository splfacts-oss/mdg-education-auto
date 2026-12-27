from datetime import datetime, timezone

import pytest

from src.trend_hunter import TrendResearchError, collect_trend_signals


class FakeResponse:
    status_code = 200

    def json(self):
        return {
            "items": [
                {
                    "id": {"videoId": "abc123"},
                    "snippet": {
                        "title": "Quadratic equations explained",
                        "channelTitle": "Example Education",
                        "publishedAt": "2026-12-26T10:00:00Z",
                    },
                }
            ]
        }


class FakeSession:
    def __init__(self):
        self.calls = []

    def get(self, url, *, params, timeout):
        self.calls.append((url, params, timeout))
        return FakeResponse()


def test_collects_recent_youtube_video_signals():
    session = FakeSession()
    now = datetime(2026, 12, 27, 0, 0, tzinfo=timezone.utc)

    results = collect_trend_signals(
        ["maths"], api_key="test-key", session=session, now=now
    )

    assert len(results) == 1
    assert results[0]["video_id"] == "abc123"
    assert results[0]["source_url"] == "https://www.youtube.com/watch?v=abc123"
    assert session.calls[0][1]["publishedAfter"] == "2026-12-20T00:00:00Z"
    assert session.calls[0][1]["regionCode"] == "IN"


def test_api_key_is_required(monkeypatch):
    monkeypatch.delenv("YOUTUBE_API_KEY", raising=False)
    with pytest.raises(TrendResearchError, match="YOUTUBE_API_KEY"):
        collect_trend_signals(["science"], api_key=None)


def test_rejects_invalid_result_limit():
    with pytest.raises(ValueError):
        collect_trend_signals(["science"], api_key="test-key", per_subject=100)
