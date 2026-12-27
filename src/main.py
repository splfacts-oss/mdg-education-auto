"""Command-line entry point for the education automation project."""
import argparse
import json
import sys

from src.config import ConfigError, load_config
from src.pipeline import build_dry_run_plan
from src.trend_hunter import TrendResearchError, collect_trend_signals


def main() -> int:
    parser = argparse.ArgumentParser(description="Mala Devi Gurukul Shorts automation")
    parser.add_argument("--config", default="config.yaml", help="Path to YAML config")
    parser.add_argument("--dry-run", action="store_true", help="Print the planned pipeline")
    parser.add_argument(
        "--research-trends",
        action="store_true",
        help="Collect recent YouTube trend signals (requires YOUTUBE_API_KEY)",
    )
    args = parser.parse_args()

    try:
        config = load_config(args.config)
        if args.dry_run:
            print(json.dumps(build_dry_run_plan(config), ensure_ascii=False, indent=2))
            return 0

        if args.research_trends:
            research = config.get("research", {})
            results = collect_trend_signals(
                config["content"].get("subjects", []),
                lookback_days=research.get("trend_lookback_days", 7),
                per_subject=research.get("competitor_video_limit", 10),
            )
            print(json.dumps(results, ensure_ascii=False, indent=2))
            return 0

        print("Configuration is valid. Use --dry-run to inspect the pipeline.")
        print("Use --research-trends to collect recent YouTube trend signals.")
        print("Script generation, rendering, and YouTube upload are not enabled yet.")
        return 0
    except (ConfigError, TrendResearchError, OSError, ValueError) as error:
        print(f"Project error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
