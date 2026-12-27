"""Command-line entry point for the education automation project."""
import argparse
import json
import sys

from src.config import ConfigError, load_config
from src.pipeline import build_dry_run_plan


def main() -> int:
    parser = argparse.ArgumentParser(description="Mala Devi Gurukul Shorts automation")
    parser.add_argument("--config", default="config.yaml", help="Path to YAML config")
    parser.add_argument("--dry-run", action="store_true", help="Print the planned pipeline")
    args = parser.parse_args()

    try:
        config = load_config(args.config)
        if args.dry_run:
            print(json.dumps(build_dry_run_plan(config), ensure_ascii=False, indent=2))
            return 0

        print("Configuration is valid. Use --dry-run to inspect the pipeline.")
        print("Live research, rendering, and YouTube upload are not enabled yet.")
        return 0
    except (ConfigError, OSError) as error:
        print(f"Configuration error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
